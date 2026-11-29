"""Builds the Utah FORGE phase 7 D notebook 08 (run: python make_notebooks_phase7d.py, then execute it).

Notebook 08 tests the claim that the tracer misfit "barely changes the heat results", under the pass rule written and
committed before any run (08_PASS_RULE.md), and states the trained range of the decision chart (part 7 of the case).
The published numbers are written once to results/published_phase7d.json (python make_notebooks_phase7d.py --publish
computes them from results/kai_engine_phase7d.json); the notebook stops if a re-run moves any of them."""
import nbformat as nbf

from make_notebooks import nb

SETUP8 = """import json, pathlib, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
warnings.filterwarnings("ignore")
plt.rcParams.update({"figure.dpi": 110, "axes.grid": False, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "legend.frameon": False, "savefig.bbox": "tight", "savefig.facecolor": "white"})
GOLD, CHARCOAL, GRANITE, BLUE, GREY = "#c9a227", "#26292e", "#b5838d", "#2a78d6", "#8a8f98"     # KAI energy palette
pathlib.Path("results").mkdir(exist_ok=True); pathlib.Path("figures").mkdir(exist_ok=True)
E = json.loads(pathlib.Path("results/kai_engine_phase7d.json").read_text())     # KAI engine run (simulated)
P6 = json.loads(pathlib.Path("results/kai_engine_phase6.json").read_text())     # the published case
S, RULE = E["summary"], E["rule"]
assert RULE["reference_run"] == P6["run_id"], "the rule refers to another phase 6 run"
def pct(d, f="{:.1f}"):
    return f"{f.format(d['P50'])} ({f.format(d['P10'])} to {f.format(d['P90'])})"
print(E["label"]); print("run id:", E["run_id"]); print("reference:", P6["run_id"])"""

NOW = """now = {"verdict": S["verdict"], "members_ok": S["ok"], "observed_lo_h": OBS_LO, "observed_hi_h": OBS_HI,
       "tracer_f1_rec5_P50": S["tracer_f1_recovery_5pct_h"]["P50"],
       "worst_dT30_c": S["worst"]["dT30_c"], "worst_dbt_rel": S["worst"]["dbreakthrough_rel"]}
for e in ("f_lo", "f_mid", "f_hi"):
    for p in ("P10", "P50", "P90"):
        now[f"{e}_{p}"] = S["f"][e][p]
for e in ("f_lo", "f_mid", "f_hi", "f1"):
    for q in ("5", "10", "20"):
        F = S["forecast"][e][q]
        for p in ("P10", "P50", "P90"):
            now[f"T30_{e}_{q}_{p}"] = F["T_prod_end_c"][p]
            now[f"bt_{e}_{q}_{p}"] = F["breakthrough_years"][p]
        if e != "f1":
            now[f"pass_{e}_{q}"] = bool(F["pass_T"] and F["pass_breakthrough"])
for q in ("5", "10", "20"):
    now[f"ref_T30_{q}"] = RULE["reference"][q]["T_prod_end_c"]; now[f"ref_bt_{q}"] = RULE["reference"][q]["breakthrough_years"]
now.update({"trained_spacing_lo_m": TRAINED[0], "trained_spacing_hi_m": TRAINED[1], "proxy_spacing_lo_m": PROXY[0], "proxy_spacing_hi_m": PROXY[1],
            "forge_tie_spacing_m": TIE_M, "surrogate_rmse_c": RMSE, "pair_distance_median_m": PAIR["median"],
            "pair_distance_min_m": PAIR["min"], "pair_distance_max_m": PAIR["max"], "pair_vertical_median_m": PAIR["vertical"],
            "pair_horizontal_median_m": PAIR["horizontal"]})"""

WEB = """def band(d):
    return {k: d[k] for k in ("P10", "P50", "P90")}
web = {"run_id": E["run_id"], "verdict": S["verdict"], "robust": S["robust"], "observed_h": [OBS_LO, OBS_HI],
       "rule": {"dT30_c": RULE["max_abs_dT30_c"], "dbt_rel": RULE["max_rel_dbreakthrough"], "committed": RULE["committed"]},
       "f": {e: band(S["f"][e]) for e in ("f_lo", "f_mid", "f_hi")}, "tracer_f1_rec5_h": band(S["tracer_f1_recovery_5pct_h"]),
       "rows": [{"rate": q, "end": e, "T30": band(S["forecast"][e][q]["T_prod_end_c"]), "bt": band(S["forecast"][e][q]["breakthrough_years"]),
                 "dT30": S["forecast"][e][q]["dT30_p50_c"], "dbt": S["forecast"][e][q]["dbreakthrough_p50_rel"],
                 "pass": None if e == "f1" else bool(S["forecast"][e][q]["pass_T"] and S["forecast"][e][q]["pass_breakthrough"])}
                for q in ("5", "10", "20") for e in ("f_lo", "f_mid", "f_hi", "f1")],
       "reference": RULE["reference"], "worst": S["worst"],
       "decision": {"trained_spacing_m": list(TRAINED), "proxy_spacing_m": list(PROXY), "forge_tie_spacing_m": TIE_M, "rmse_c": RMSE,
                    "spacing_error": 0.20, "checks": CHECKS,
                    "assumption": "Outside the trained range the chart is extrapolated: it assumes that stimulation at that spacing makes a connected network like today's 16A/16B one."},
       "pair": PAIR}"""

CHECK = """published = PUBLISHED_NB8
for k, v in published.items():
    x = now[k]
    if isinstance(v, (str, bool)) or v is None or x is None:
        assert x == v, (k, x, v)
    else:
        assert abs(x - v) <= 0.02 * abs(v) + 0.01, (k, x, v)
pathlib.Path("results/nb8_tracer_versus_heat.json").write_text(json.dumps({"published": now, "web": web, "run_id": E["run_id"]}, indent=1))
print(f"all {len(published)} published numbers reproduced")"""

OBS = """tr = pd.read_csv("data/tracers_2024_circulation.csv")
t4 = tr[tr.tracer == 4].assign(t=lambda d: d.sample_t_h - d.injected_t_h)
after = t4[t4.t >= 0].sort_values("t")
first_pos = float(after[after.c_ppb > 0].t.iloc[0])
last_clean = float(after[(after.c_ppb <= 0) & (after.t < first_pos)].t.iloc[-1])
OBS_LO, OBS_HI = E["observed"]["first_detection_bracket_h"]
assert abs(last_clean - OBS_LO) < 0.1 and abs(first_pos - OBS_HI) < 0.1, (last_clean, first_pos)
print(f"tracer 4: last clean sample {last_clean:.2f} h, first positive {first_pos:.2f} h after injection (GDR 1701, DOI 10.15121/2507443, CC BY 4.0)")"""

PAIRC = """d = pd.read_csv("data/trajectories_16A_16B.csv")
FT = 0.3048
def open_pts(w, a, b):
    x = d[d.well == w][["md_m", "easting", "northing", "elev_m"]].to_numpy()
    return x[(x[:, 0] >= a * FT) & (x[:, 0] <= b * FT)]
A, B = open_pts("16A(78)-32", 9270.0, 10938.3), open_pts("16B(78)-32", 9240.0, 10700.97)   # open intervals (GDR 1683 report)
D = np.sqrt(((B[:, None, 1:] - A[None, :, 1:]) ** 2).sum(-1)); j = D.argmin(1); dmin = D.min(1)
PAIR = {"median": float(np.median(dmin)), "min": float(dmin.min()), "max": float(dmin.max()),
        "vertical": float(np.median(B[:, 3] - A[j, 3])), "horizontal": float(np.median(np.hypot(*(B[:, 1:3] - A[j, 1:3]).T))),
        "how": "closest distance from each 10 m point of the 16B open interval to the 16A open interval, GDR 1646 trajectories"}
print(f"16B to 16A in the open intervals: {PAIR['median']:.0f} m median ({PAIR['min']:.0f}-{PAIR['max']:.0f} m); "
      f"16B is about {PAIR['vertical']:.0f} m above and {PAIR['horizontal']:.0f} m beside 16A")"""

DEC = """Dc = P6["decision"]
CHECKS = [{"spacing_m": c["spacing_m"], "rate_kg_s": c["rate_kg_s"], "full_P50_c": c["full_P50_c"], "surrogate_P50_c": c["surrogate_P50_c"]}
          for c in Dc["chart_full_run_checks"]]
TRAINED = (min(c["spacing_m"] for c in CHECKS), max(c["spacing_m"] for c in CHECKS))   # the notebook's own validation runs
PROXY = (75.0, 800.0)                                                                  # the proxy training design (kai-engine decision.INPUTS)
TIE_M = float(Dc["tie_runs"][0]["params"]["spacing_m"])                                # where the proxy is tied to the FORGE ensemble
RMSE = Dc["surrogate_validation"]["T_prod_end_c"]["held_out"]["gp"]["rmse"]
display(pd.DataFrame(CHECKS).round(1))
print(f"trained range (full-run checks): {TRAINED[0]:.0f}-{TRAINED[1]:.0f} m; proxy design {PROXY[0]:.0f}-{PROXY[1]:.0f} m; "
      f"tied to FORGE at {TIE_M:.0f} m; surrogate held-out RMSE {RMSE:.1f} °C")"""

nb8 = nb([
("md", """# 8 · Tracer versus heat: does the tracer misfit change the heat results?

**KAI-GeoEnergy · KAI Reservoir Lab · Utah FORGE, Milford, Utah (USA)**

The published case (notebook 7) matches the August 2024 circulation pressures but returns 5 % of a tracer in about 0.19 h, against first detection of the 2024 nanoparticle tracers within 4.5–10.5 h. The case page said this misfit "barely changes the heat results". This notebook tests that sentence.

**The pass rule was written and committed before any run** ([08_PASS_RULE.md](08_PASS_RULE.md), 28 Nov 2026) and is not changed here:

* the hydraulic aperture b_h (permeability, cubic law) is refitted to the August 2024 pressure difference in every new model, so the pressure match holds;
* a separate transport/storage aperture b_t = f · b_h sets the fracture porosity the tracer and the fracture water move through (f · φ_h); permeability does not change;
* heat moves between the fracture water and the rock blocks by conduction (dual continuum, 8 MINC shells, local thermal non-equilibrium; the phase 5 model and each member's phase 5 fracture spacing);
* per member, f_lo and f_hi bring the model's 5 % tracer recovery to 4.5 h and 10.5 h; f_mid = √(f_lo · f_hi);
* **"heat results are robust" only if**, at each rate (5, 10, 20 kg/s) and each of f_lo, f_mid, f_hi, the 30-year produced temperature P50 moves by **≤ 3 °C** and the breakthrough P50 by **≤ 15 %** against the published case. Otherwise the verdict is **fail**, the case page says so with the new numbers and the old sentence goes.

Reported beside the verdict, not scored: the same dual-continuum model with f = 1, which separates the effect of b_t from the effect of the heat model.

Part 2 states the trained range of the decision chart (case part 7) and the assumption outside it. Everything modelled is **simulated** (KAI engine TPFA solver); the decision chart values are **surrogate** values. Data: Utah FORGE, U.S. Department of Energy, via the Geothermal Data Repository (OpenEI), CC BY 4.0."""),
("code", SETUP8),
("md", """## 1 · The target: when the 2024 tracers arrived

QuantumPro nanoparticle tracers were injected into 16A(78)-32 during the August 2024 test and sampled at 16B(78)-32 (GDR 1701, Guo, Oliver and Shokanov 2024, DOI 10.15121/2507443, CC BY 4.0). The report gives no injected tracer mass for the circulation test, so a measured 5 % recovery time cannot be computed. Tracer 4 is the only one with a clean sample after injection before its first positive one, which brackets first arrival. Recomputed from the samples:"""),
("code", OBS),
("md", """## 2 · The b_t range that matches the tracer

Per member, the transport/storage aperture factor f at which the model's 5 % recovery of a 30-minute pulse reaches 4.5 h and 10.5 h (b_h refitted to the August pressures at each f)."""),
("code", """rows = []
for i, m in enumerate(E["members"]):
    if not m.get("ok"):
        rows.append({"member": i, "failed": m.get("error")}); continue
    rows.append({"member": i, "f = 1: 5 % recovery (h)": m["f1"]["tracer"]["recovery_5pct_h"],
                 **{f"{e}": m["ends"][e]["f"] for e in ("f_lo", "f_mid", "f_hi")},
                 **{f"{e}: 5 % recovery (h)": m["ends"][e]["tracer"]["recovery_5pct_h"] for e in ("f_lo", "f_hi")},
                 "f for first arrival at 10.5 h": m["f_first_arrival_10p5h"]})
display(pd.DataFrame(rows).round(2))
print("members run:", S["ok"], "of", S["members"])
for e in ("f_lo", "f_mid", "f_hi"):
    print(f"{e}: {pct(S['f'][e])}")
print(f"f = 1 (b_t = b_h): 5 % recovery after {pct(S['tracer_f1_recovery_5pct_h'], '{:.2f}')} h; largest share of cells capped at the total porosity: {S['capped_cells_fraction_max']:.3f}")
fa = S["f_first_arrival_10p5h"]
print("f at which the first arrival (5 % of the peak) reaches 10.5 h, P50:", f"{fa['P50']:.0f}" if fa["P50"] < 1999 else "beyond the search bound of 2,000 (not reached)")"""),
("md", """**Reading.** The fractures that carry the pressure need a transport and storage volume tens of times larger than the cubic law gives to carry the tracer as slowly as measured. Rough, channelled fractures with dead-end pore space behave like that. Permeability, and so the pressure match, are unchanged."""),
("md", """## 3 · The 30-year doublet with the matched b_t, against the published case"""),
("code", """tab = []
for q in ("5", "10", "20"):
    ref = RULE["reference"][q]
    for e in ("f_lo", "f_mid", "f_hi", "f1"):
        F = S["forecast"][e][q]
        tab.append({"rate, kg/s": q, "b_t": {"f1": "f = 1 (not scored)"}.get(e, e), "T30 P50 (P10-P90), °C": pct(F["T_prod_end_c"]),
                    "published T30 P50": ref["T_prod_end_c"], "ΔT30, °C": round(F["dT30_p50_c"], 1),
                    "breakthrough P50 (P10-P90), years": pct(F["breakthrough_years"], "{:.2f}"), "published": ref["breakthrough_years"],
                    "Δ breakthrough": f"{F['dbreakthrough_p50_rel'] * 100:+.0f} %",
                    "pass": "" if e == "f1" else ("pass" if F["pass_T"] and F["pass_breakthrough"] else "fail")})
display(pd.DataFrame(tab))
print(f"VERDICT: {S['verdict'].upper()} (worst |ΔT30| {S['worst']['dT30_c']:.1f} °C against {RULE['max_abs_dT30_c']} °C; "
      f"worst |Δ breakthrough| {S['worst']['dbreakthrough_rel'] * 100:.0f} % against {RULE['max_rel_dbreakthrough'] * 100:.0f} %)")"""),
("code", """fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.8))
qs = ["5", "10", "20"]; x = np.arange(3); w = 0.17
for k, (e, c) in enumerate((("ref", CHARCOAL), ("f1", GREY), ("f_lo", BLUE), ("f_mid", GOLD), ("f_hi", GRANITE))):
    for a, key, rk in ((ax[0], "T_prod_end_c", "T_prod_end_c"), (ax[1], "breakthrough_years", "breakthrough_years")):
        if e == "ref":
            y = [RULE["reference"][q][rk] for q in qs]; lo = hi = y
        else:
            y = [S["forecast"][e][q][key]["P50"] for q in qs]
            lo = [S["forecast"][e][q][key]["P10"] for q in qs]; hi = [S["forecast"][e][q][key]["P90"] for q in qs]
        a.bar(x + (k - 2) * w, y, w, color=c, label={"ref": "published (phase 6)", "f1": "dual continuum, f = 1"}.get(e, f"dual continuum, {e}"),
              yerr=[np.subtract(y, lo), np.subtract(hi, y)] if e != "ref" else None, capsize=2, error_kw={"lw": 0.8})
for a, t in zip(ax, ("30-year produced temperature, P50 (P10–P90), °C", "Thermal breakthrough, P50 (P10–P90), years")):
    a.set_xticks(x, [f"{q} kg/s" for q in qs]); a.set_title(t)
ax[1].legend(fontsize=8)
fig.suptitle("Tracer-matched transport aperture against the published case (simulated)", y=1.03)
fig.savefig("figures/forge_tracer_vs_heat.png"); plt.show()"""),
("code", """d_bt = max(abs(S["forecast"][e][q]["breakthrough_years"]["P50"] / S["forecast"]["f1"][q]["breakthrough_years"]["P50"] - 1) for e in ("f_lo", "f_mid", "f_hi") for q in ("5", "10", "20"))
d_T = max(abs(S["forecast"][e][q]["T_prod_end_c"]["P50"] - S["forecast"]["f1"][q]["T_prod_end_c"]["P50"]) for e in ("f_lo", "f_mid", "f_hi") for q in ("5", "10", "20"))
print(f"matched b_t against f = 1, same heat model: 30-year temperature within {d_T:.2f} °C, breakthrough within {d_bt * 100:.1f} %")"""),
("md", """**Reading.** Compare the f = 1 bars with the f_lo, f_mid and f_hi bars: that difference is what the tracer-matched transport aperture alone does. Compare the f = 1 bars with the published case: that difference is what moving from one temperature per cell to heat conducting out of the rock blocks does. The verdict above is scored on the model the rule names (dual continuum with the matched b_t) against the published case, so it counts both."""),
("md", """## 4 · The decision chart (case part 7): what is trained and what is extrapolated

The chart's spacings come from a proxy doublet whose stimulated slab is tied to the FORGE ensemble at one spacing, and from a surrogate trained on 100 proxy runs across 75–800 m and checked on 25 held-out runs. Its own full-run checks (8 members each, the surrogate against full proxy runs) were made at the spacings below. **Only that range is drawn as a solid result on the case page.** Outside it the chart is greyed and labelled *extrapolated: assumes a connected stimulated network at this spacing*. The range is not widened without new runs.

Everywhere on the chart, and not only outside the trained range, the spacings assume that stimulation at a larger spacing makes a connected network like today's 16A/16B one; FORGE's data show that network at one spacing only. The surrogate's held-out error stays beside the chart (read spacings as ±20 %)."""),
("code", DEC),
("md", """## 5 · How far apart 16A and 16B are

The case page used to say "a well pair 100 m apart". From the GDR 1646 trajectories, along the open intervals (16A from 9,270 ft MD, 16B from 9,240 ft MD, to total depth; GDR 1683 report):"""),
("code", PAIRC),
("md", """## 6 · Published numbers

The case page, the FAQ and the session report quote the numbers below; the notebook stops if a re-run moves any of them by more than 2 %."""),
("code", NOW + "\n" + WEB + "\nprint(json.dumps(now, indent=1))"),
("code", CHECK),
("md", """**Limits.** The tracer is conservative and does not diffuse into the matrix (nanoparticles do not enter the granite pores: stated, not tested); f is uniform in each member; the target is a first-detection bracket because no injected mass is reported, so it constrains 5 % recovery loosely; b_t changes porosity only, not permeability; the dual-continuum spacing is the phase 5 one. Everything modelled is simulated; the decision chart is a surrogate."""),
])

if __name__ == "__main__":
    import json
    import pathlib
    import sys

    if "--publish" in sys.argv:
        ns = {"display": lambda *a, **k: None}
        quiet = lambda s: s.replace("print(", "(lambda *a, **k: None)(")  # noqa: E731
        for part in (SETUP8, OBS, DEC, PAIRC, NOW):
            exec(quiet(part), ns)
        pathlib.Path("results/published_phase7d.json").write_text(json.dumps({"nb8": ns["now"]}, indent=1))
        print("wrote results/published_phase7d.json")
        sys.exit(0)
    p = pathlib.Path("results/published_phase7d.json")
    if not p.exists():
        sys.exit("results/published_phase7d.json missing (run with --publish first)")
    pub = json.loads(p.read_text())
    for c in nb8.cells:
        c.source = c.source.replace("PUBLISHED_NB8", repr(pub["nb8"]))
    nbf.write(nb8, "08_tracer_versus_heat.ipynb")
    print("wrote 08_tracer_versus_heat.ipynb")
