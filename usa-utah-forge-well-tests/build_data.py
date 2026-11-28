"""Utah FORGE well tests: turn the GDR downloads in data/raw/ into clean pressure-rate CSVs in data/.

    python -I build_data.py      # reads data/raw/ (see DATA.md for the files and their SHA-256), writes data/

Writes
* data/16A_stage1_surface.csv      16A(78)-32 stage 1, April 2022 (GDR 1379): surface pressure and slurry rate, then the
                                   4-hour shut-in from the rig's wellhead gauge, up to the start of flowback
* data/16B_MF1..MF7_downhole.csv   16B(78)-32 minifracs, June-July 2023 (GDR 1570): straddle-interval gauge pressure and
                                   the RCX pump rate, signed (+ into the interval, - withdrawn from it, 0 packer work)
* data/58-32_2017_downhole.csv     58-32 open-hole tests, September 2017 (GDR 1109): gauge pressure and flow rate
* data/conversions.json            units, conversions, time origins and every processing choice

Columns in every CSV: time_s (s from the start of the first injection), pressure_MPa, rate_m3_min (injection positive),
then file-specific columns. Data credit: Utah FORGE, U.S. Department of Energy, via the Geothermal Data Repository
(OpenEI), CC BY 4.0.
"""
from __future__ import annotations

import hashlib
import json
import pathlib

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
RAW, OUT = HERE / "data" / "raw", HERE / "data"
PSI_MPA = 0.00689475729          # 1 psi in MPa (exact to 9 digits: 6.894757293168 kPa)
BBL_M3 = 0.158987294928          # 1 US oil barrel in m3 (exact)
CC_M3 = 1e-6

SHA = {  # downloaded 28 Nov 2026
    "gdr1379/16A78-32_Stimulation_Stage 1.zip": "6f4e164ddbeb5b2ba2f0d5bf11ae6beac3bddc3ade8d78a516206980d1112eeb",
    "gdr1379/28044193-Pason EDR.csv": "da3e4680e3beda88832afbbf5b9dfa49bf28364f1b09e461e446539f0259f50f",
    "gdr1570/Baker Hughes Minifrac.zip": "ae07b973b1e9d90dabef58fd95c24222457b1ba0e66e4fef2afb00fe04541290",
    "gdr1109/58-32_Phase2B_injection_data_pressure.csv": "958dbaf67badc27460d8510e02779c930ff65c67f49bd007dd50459d434d5c44",
    "gdr1109/58-32_Phase2B_injection_data_flow.csv": "8e2b9e07371821ed7ce2bf3e02c64b745b46cb328da3d742a7253aca398ca3f8",
}


def check(rel: str) -> pathlib.Path:
    p = RAW / rel
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    if h != SHA[rel]:
        raise ValueError(f"{rel}: SHA-256 {h} differs from {SHA[rel]}")
    return p


def member(zip_path: pathlib.Path, suffix: str) -> bytes:
    import zipfile
    with zipfile.ZipFile(zip_path) as z:
        (name,) = [n for n in z.namelist() if n.endswith(suffix)]
        return z.read(name)


# ---------------------------------------------------------------- 16A(78)-32 stage 1 (GDR 1379)
def read_fpa(raw: bytes):
    lines = [l for l in raw.decode("latin-1").replace("\r", "").split("\n") if l.strip()]
    i0 = lines.index("*Names of Data Channels:") + 1
    i1 = next(i for i, l in enumerate(lines) if l.startswith("*Start of data"))
    names = [l.split("\t")[0].strip() for l in lines[i0:i1] if not l.startswith("*")]
    rows = [l.split() for l in lines[i1 + 1:]]
    assert all(len(r) == len(names) for r in rows)
    start = next(l for l in lines if l.startswith("*Start date and time:")).split(":", 1)[1].strip()
    return pd.DataFrame(np.array(rows, float), columns=names), pd.Timestamp(start)


def stage1_16a(notes: dict) -> None:
    fpa, rec_start = read_fpa(member(check("gdr1379/16A78-32_Stimulation_Stage 1.zip"), "Stage 1.FPA"))
    t_min, p_psi, q_bpm = fpa["Time (min)"].values, fpa["A1: Treating Pressure"].values, fpa["Slurry Rate"].values
    # The well is open to the treating line from ~20.4 min (static wellhead ~2,358 psi); before that the iron was bled
    # down and pressure-tested (line not open to the well), so the record before 20.5 min is dropped.
    open_ = t_min >= 20.5
    static = np.median(p_psi[(t_min >= 20.6) & (t_min <= 21.1)])
    k0 = np.flatnonzero(open_ & (t_min > 21.0) & (p_psi > static + 20))[0]   # first pressure rise = start of injection
    t0_min = t_min[k0]
    lib = pd.DataFrame({"time_s": (t_min[open_] - t0_min) * 60, "pressure_MPa": p_psi[open_] * PSI_MPA,
                        "rate_m3_min": q_bpm[open_] * BBL_M3, "source": "liberty_treating_pressure"})

    # Pason EDR wellhead pressure continues the shut-in. Its clock is aligned to the Liberty record by matching the
    # overlapping ~9 minutes of shut-in pressure (best offset found by least squares, see conversions.json).
    pason = pd.read_csv(check("gdr1379/28044193-Pason EDR.csv"), usecols=[0, 1, 25, 8], na_values=[-999.25])
    pason["t"] = pd.to_datetime(pason.iloc[:, 0] + " " + pason.iloc[:, 1], format="%m/%d/%Y %H:%M:%S")
    whp = pason.set_index("t")["WELLHEAD PSI (PSI (G))"]
    flow = pason.set_index("t")["FLOW METER (GAL)"]
    win = rec_start + pd.to_timedelta([t_min[0] * 60 - 2 * 3600, t_min[-1] * 60 + 3600], unit="s")
    whp_w = whp[(whp.index >= win[0]) & (whp.index <= win[1])]
    offsets = np.arange(-70 * 60, -40 * 60 + 1)
    tail = t_min > 175
    rms = []
    for off in offsets:
        tt = rec_start + pd.to_timedelta(t_min[tail] * 60 + off, unit="s")
        pp = whp_w.reindex(tt, method="nearest", tolerance=pd.Timedelta("1s")).values
        ok = np.isfinite(pp) & (pp > 10)
        rms.append((np.sqrt(np.mean((pp[ok] - p_psi[tail][ok]) ** 2)) if ok.sum() > 300 else np.inf, off, int(ok.sum()),
                    float(np.mean(pp[ok] - p_psi[tail][ok])) if ok.sum() else np.nan))
    best = min(rms)
    off = int(best[1])
    t0_clock = rec_start + pd.to_timedelta(t0_min * 60 + off, unit="s")      # injection start on the Pason clock
    lib_end = rec_start + pd.to_timedelta(t_min[-1] * 60 + off, unit="s")
    after = whp[(whp.index > lib_end) & (whp.index < lib_end + pd.Timedelta("6h"))]
    fl = flow[(flow.index > lib_end)]
    fb_start = fl[fl > 10].index[0]                                           # flowback meter starts reading
    after = after[after.index < fb_start]
    # the last minutes before the flowback meter reads hold valve work (sudden drops of > 15 psi in 5 s): cut at the first
    late = after[after.index > fb_start - pd.Timedelta("60min")]
    jump = late.diff(5) < -15
    cut = late.index[jump.values][0] if jump.any() else fb_start
    after = after[after.index < cut - pd.Timedelta("5s")]
    pas = pd.DataFrame({"time_s": (after.index - t0_clock).total_seconds(), "pressure_MPa": after.values * PSI_MPA,
                        "rate_m3_min": 0.0, "source": "pason_wellhead_pressure"})
    out = pd.concat([lib, pas], ignore_index=True)
    out.to_csv(OUT / "16A_stage1_surface.csv", index=False, float_format="%.6g")

    q = q_bpm[t_min >= t0_min]
    inj = np.flatnonzero(q > 0.3)
    notes["16A_stage1_surface.csv"] = {
        "well": "16A(78)-32", "test": "Stage 1 hydraulic stimulation, 16-17 April 2022 (slickwater, step-up to 50 bpm, "
                                      "step-down, 4-hour shut-in, then flowback)",
        "source": "GDR 1379: Liberty FPA record (Stage 1.zip) + Pason EDR 1-s CSV",
        "pressure": "SURFACE pressure (psi gauge as recorded) converted to MPa; Liberty 'A1: Treating Pressure' to "
                    f"{t_min[-1] - t0_min:.2f} min after t0, then Pason 'WELLHEAD PSI (PSI (G))'. Not corrected to "
                    "bottom hole (no hydrostatic or friction correction).",
        "interval": "open hole below the 7-in casing shoe at 10,787 ft MD (EOJ report); the check-shot perforation at "
                    "10,826-10,828 ft MD; CSM (GDR 1408) gives ~8512 ft TVD, 68 deg from vertical",
        "rate": "Liberty 'Slurry Rate' (bpm) x 0.158987294928 = m3/min; set to 0 in the Pason part (well shut in; the "
                "EOJ report says the well was shut in for four hours before flowback)",
        "t0": f"Liberty record minute {t0_min:.4f} (first sample after the well was opened where treating pressure "
              f"exceeds the static {static:.1f} psi by 20 psi); Pason clock {t0_clock}",
        "liberty_record_start_header": str(rec_start),
        "clock_offset_s_liberty_to_pason": off,
        "clock_alignment": {"rms_psi": round(best[0], 2), "overlap_samples": best[2], "mean_pason_minus_liberty_psi":
                            round(best[3], 2), "searched_s": [int(offsets[0]), int(offsets[-1])]},
        "shut_in_time_s": float((t_min[t0_min <= t_min][inj[-1]] - t0_min) * 60 + 1.0),
        "flowback_start_pason_clock": str(fb_start),
        "record_cut_pason_clock": str(cut),
        "rows_dropped": "Liberty record before minute 20.5 (line bleed-down and pressure test, line not open to well)",
        "sampling_s": 1, "duration_s": float(out.time_s.iloc[-1]),
        "injected_slurry_m3": float(np.sum(q_bpm[t_min >= t0_min]) * (1 / 60) * BBL_M3),
        "injected_slurry_bbl": float(np.sum(q_bpm[t_min >= t0_min]) * (1 / 60)),
    }


# ---------------------------------------------------------------- 16B(78)-32 minifracs (GDR 1570)
def read_las(raw: bytes):
    hdr, curves, data, sec = {}, [], [], None
    for l in raw.decode("latin-1").splitlines():
        if l.startswith("~"):
            sec = l[1].upper()
            continue
        if not l.strip() or l.startswith("#"):
            continue
        if sec == "A":
            data.append([float(x) for x in l.split()])
        elif sec == "C":
            curves.append(l.split(".", 1)[0].strip())
        elif sec == "W":
            mn, rest = l.split(".", 1)
            unit = "" if rest[:1].isspace() else rest.split()[0]
            hdr[mn.strip()] = rest[len(unit):].rsplit(":", 1)[0].strip()
    A = np.array(data)
    A[A == -999.25] = np.nan
    return hdr, pd.DataFrame(A, columns=curves)


# Pump runs whose direction the rule below gets wrong, read off the record and checked against the report's cycle
# volumes (LAS record seconds, phase). Post-breakdown injection (pressure falls while the pump still injects) and the
# low-rate pumping between packer setting and cycle 1 (not attributable) are the cases.
OVERRIDES_16B = {
    "MF2": [(2265.0, 2427.1, "inject"), (6202.8, 6481.6, "inject")],
    "MF3": [(15023.0, 15420.5, "packer_or_other")],
    "MF4": [(722.8, 859.9, "packer_or_other"), (1121.5, 1440.5, "inject")],
    "MF5": [(631.1, 845.7, "packer_or_other"), (1293.1, 1560.9, "inject"), (8366.4, 8487.6, "inject")],
    "MF7": [(656.1, 847.9, "packer_or_other")],
}


def label_16b(d: pd.DataFrame, overrides=()) -> np.ndarray:
    """Direction of the RCX pump. PTFRC ('Rate (injection and flowback)') is >= 0 whether the pump injects into the
    interval, withdraws from it (flowback) or inflates/deflates the packers. Rule, per pumping event (PTFRC > 0.3 cc/s,
    pauses < 15 s merged):
      * pulsed pumping (pump on < 90 % of the event) = withdrawal (the RCX pump-out module pulses);
      * otherwise each sample: interval pressure within 30 psi of the pre-test baseline (or within 60 psi at > 25 cc/s)
        = packer_or_other (packer inflation/deflation; no interval response), else the sign of the interval pressure
        trend over +-60 s (rising = inject, falling = withdraw), runs shorter than 120 s merged into the previous run;
      * pulsed events: samples at baseline (the same two tests as below) = packer_or_other (deflation after flowback);
      * then OVERRIDES_16B."""
    t = d.TIME.values
    q = d.PTFRC.fillna(0).values
    P = d.APQJ.interpolate(limit_direction="both").values
    base = np.nanmedian(P[:200])
    on = q > 0.3
    lab = np.array(["off"] * len(t), dtype=object)
    Ps = pd.Series(P).rolling(9, center=True, min_periods=1).median()
    W = 480                                                             # 60 s at 0.125 s
    dpdt = ((Ps.shift(-W).bfill().ffill() - Ps.shift(W).bfill().ffill()) / (2 * W * 0.125)).values
    idx = np.flatnonzero(on)
    br = np.flatnonzero(np.diff(t[idx]) > 15)
    for a, b in zip(np.r_[0, br + 1], np.r_[br, len(idx) - 1]):
        i, j = idx[a], idx[b] + 1
        near = np.abs(P[i:j] - base)
        if on[i:j].mean() < 0.9:
            s = np.array(["withdraw"] * (j - i), dtype=object)
            s[(near < 30) | ((q[i:j] > 25) & (near < 60))] = "packer_or_other"
        else:
            s = np.where(dpdt[i:j] > 0, "inject", "withdraw").astype(object)
            s[(near < 30) | ((q[i:j] > 25) & (near < 60))] = "packer_or_other"
            runs, k = [], 0
            while k < len(s):
                e = k
                while e < len(s) and s[e] == s[k]:
                    e += 1
                runs.append([k, e, s[k]])
                k = e
            for r in range(1, len(runs)):
                if (runs[r][1] - runs[r][0]) * 0.125 < 120 and runs[r][2] != "packer_or_other":
                    runs[r][2] = runs[r - 1][2]
            for r0, r1, v in runs:
                s[r0:r1] = v
        lab[i:j] = s
    for a, b, v in overrides:
        lab[(t >= a) & (t <= b) & on] = v
    lab[~on] = "off"
    return lab


def segments(t, lab, q):
    """Contiguous runs of one phase (pauses < 15 s bridged), with pumped volume in litres."""
    out = []
    for k in range(len(lab)):
        v = lab[k]
        if v == "off":
            continue
        if out and out[-1][0] == v and t[k] - t[out[-1][2]] < 15:
            out[-1][2] = k
            out[-1][3] += q[k] * 0.125 / 1000
        else:
            out.append([v, k, k, q[k] * 0.125 / 1000])
    return out


def minifracs_16b(notes: dict) -> None:
    import zipfile
    zp = check("gdr1570/Baker Hughes Minifrac.zip")
    with zipfile.ZipFile(zp) as z:
        files = sorted(n for n in z.namelist() if n.endswith(".las"))
        for name in files:
            hdr, d = read_las(z.read(name))
            mf = "MF" + name.split("station")[1].split("_")[0]
            t = d.TIME.values
            qa = d.PTFRC.fillna(0).values
            lab = label_16b(d, OVERRIDES_16B.get(mf, ()))
            sign = pd.Series(lab).map({"inject": 1.0, "withdraw": -1.0}).fillna(0.0).values
            i0 = int(np.flatnonzero(lab == "inject")[0])
            keep = (t % 1.0) == 0                                        # 1-s samples, not averaged (keeps ISIP sharp)
            out = pd.DataFrame({"time_s": t[keep] - t[i0],
                                "pressure_MPa": d.APQJ.values[keep] * PSI_MPA,
                                "rate_m3_min": qa[keep] * sign[keep] * CC_M3 * 60,
                                "phase": lab[keep],
                                "pump_rate_m3_min": qa[keep] * CC_M3 * 60,
                                "packer_pressure_MPa": d.SPEP.values[keep] * PSI_MPA,
                                "gauge_temp_C": (d.RTDQJ.values[keep] - 32) / 1.8,
                                "record_time_s": t[keep]})
            out.to_csv(OUT / f"16B_{mf}_downhole.csv", index=False, float_format="%.7g")
            notes[f"16B_{mf}_downhole.csv"] = {
                "well": "16B(78)-32", "test": f"minifrac {mf} (straddle packer, Baker Hughes RCX)", "las_file": name,
                "las_date": " ".join(str(hdr.get("DATE")).split()).replace(" :", ":"), "station_MD_ft": hdr.get("DEPTHMD"), "station_TVD_ft": hdr.get("DEPTHTVD"),
                "pressure": "DOWNHOLE: APQJ, '1970JB Quartzdyne gauge pressure' in the straddle interval (LAS unit psi; "
                            "the LAS does not say absolute or gauge) x 0.00689475729 = MPa",
                "rate": "PTFRC, 'Rate (injection and flowback)' (cc/s, >= 0 in the file) x 6e-5 = m3/min. rate_m3_min "
                        "is signed by the INFERRED 'phase' (label_16b in build_data.py): + inject, - withdraw, 0 for "
                        "packer_or_other; pump_rate_m3_min keeps the unsigned recorded rate",
                "t0": f"first 'inject' sample, LAS TIME {t[i0]:.3f} s (record_time_s keeps the LAS time)",
                "overrides": OVERRIDES_16B.get(mf, []),
                "sampling_s": 1.0, "native_sampling_s": 0.125,
                "duration_s": float(t[-1] - t[0]),
                "segments_L": [{"phase": v, "start_s": round(t[a] - t[i0], 1), "end_s": round(t[b] - t[i0], 1),
                                "volume_L": round(vol, 2)} for v, a, b, vol in segments(t, lab, qa) if vol > 0.05],
            }


# ---------------------------------------------------------------- 58-32, September 2017 (GDR 1109)
CYCLES_5832 = [  # injection events in the flow file -> Xing et al. (2020) Table A1 cycles, matched by volume
    (13.10, 13.20, "C1"), (15.95, 16.15, "C2"), (16.60, 16.90, "C3"), (17.80, 18.10, "C4"), (20.40, 20.60, "C5"),
    (30.70, 30.90, "C6"), (31.85, 32.40, "C7"), (36.60, 37.70, "C8")]


def well_5832(notes: dict) -> None:
    p = pd.read_csv(check("gdr1109/58-32_Phase2B_injection_data_pressure.csv"))
    f = pd.read_csv(check("gdr1109/58-32_Phase2B_injection_data_flow.csv"))
    p.columns, f.columns = ["h", "psi", "mpa"], ["h", "bpm", "lpm"]
    t0_h = f.h[f.bpm > 0].iloc[0]
    q = pd.merge_asof(p[["h"]], f[["h", "bpm"]], on="h", direction="backward", tolerance=2 / 3600)
    q.loc[(p.h < f.h.iloc[0]) | (p.h > f.h.iloc[-1]), "bpm"] = np.nan        # outside the flow record: unknown
    cyc = np.array([""] * len(p), dtype=object)
    for a, b, c in CYCLES_5832:
        fr = f[(f.h >= a) & (f.h <= b) & (f.bpm > 0)]
        cyc[(p.h >= fr.h.iloc[0]) & (p.h <= fr.h.iloc[-1])] = c
    out = pd.DataFrame({"time_s": (p.h - t0_h) * 3600, "pressure_MPa": p.psi * PSI_MPA,
                        "rate_m3_min": q.bpm.values * BBL_M3, "cycle": cyc})
    out.to_csv(OUT / "58-32_2017_downhole.csv", index=False, float_format="%.7g")
    vols = {}
    for a, b, c in CYCLES_5832:
        fr = f[(f.h >= a) & (f.h <= b)]
        vols[c] = round(float(fr.lpm.sum() / 60 / 1000), 3)                    # 1-s samples, L/min -> m3
    notes["58-32_2017_downhole.csv"] = {
        "well": "58-32 (MU-ESW1)", "test": "open-hole injection tests, September 2017 (micro-HF cycles, DFITs, step-rate)",
        "source": "GDR 1109 pressure CSV (3-s, some 30-s steps) and flow CSV (1 s)",
        "pressure": "'Pressure (psi)' x 0.00689475729 = MPa (matches the file's own MPa column to 1e-7). The GDR page "
                    "does not say where the gauge was. It reads ~11.8 psi at the start and rises over ~7.5 h to a "
                    "steady ~3,110 psi before the first injection, i.e. it behaves like a memory gauge run into the "
                    "well (inferred, not stated); gauge depth NOT VERIFIED.",
        "rate": "'Flow (barrel/min)' (0.1 bpm resolution) x 0.158987294928 = m3/min; NaN before 13.1525 h and after "
                "37.6489 h, where the flow file has no record (the pressure shows the well shut in after 37.65 h)",
        "t0": f"first non-zero flow, file time {t0_h} h",
        "cycle": "injection cycles labelled C1-C8 by matching the volumes to Xing, McLennan and Moore (2020) Table A1 "
                 "(inferred, the GDR files carry no cycle labels)",
        "cycle_volumes_m3_from_flow_file": vols,
        "sampling_s": "3 (some 1, 2, 5 and 30)", "duration_s": float(out.time_s.iloc[-1] - out.time_s.iloc[0]),
    }


def main() -> None:
    notes = {"_units": {"psi_to_MPa": PSI_MPA, "bbl_to_m3": BBL_M3, "cc_to_m3": CC_M3,
                        "time_s": "seconds from the start of the first injection of the test (negative = before)",
                        "rate_m3_min": "injection into the well/interval positive, withdrawal negative",
                        "pressure_MPa": "as recorded (surface or downhole, see each file); no corrections"}}
    stage1_16a(notes)
    minifracs_16b(notes)
    well_5832(notes)
    (OUT / "conversions.json").write_text(json.dumps(notes, indent=1, default=str))
    print("wrote", ", ".join(sorted(n for n in notes if not n.startswith("_"))))


if __name__ == "__main__":
    main()
