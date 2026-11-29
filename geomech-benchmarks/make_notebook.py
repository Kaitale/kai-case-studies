"""Builds 01_geomech_benchmarks.ipynb (run: python make_notebook.py, then execute it, e.g. with .github/run_notebooks.py).

The notebook reads results/geomech_benchmarks.json (the KAI engine's geomechanics benchmark run, OpenGeoSys 6, schema
kai.benchmarks/1), recomputes every exact answer with gm_tools.py, checks each pass flag against its own rule, and
re-derives the Utah FORGE comparison from the GDR catalogues (CC BY 4.0, fetched at run time, SHA-256 checked)."""
import nbformat as nbf

C = [
("md", """# KAI-GeoEnergy geomechanics benchmarks, recomputed

Coupled screening (one-way, linear poro- and thermo-elasticity) run in **OpenGeoSys 6** by the KAI engine; the results
file is `results/geomech_benchmarks.json`. This notebook recomputes the exact answers independently (`gm_tools.py`) and
stops if any number disagrees. **Earthquake magnitudes are bounds and estimates, not predictions.** Pass rules were
committed before any run. Screening, not bankable engineering."""),
("code", """import json, math, hashlib, io, zipfile, csv, urllib.request, pathlib
import numpy as np, matplotlib.pyplot as plt
import gm_tools as gt
E = json.loads(pathlib.Path("results/geomech_benchmarks.json").read_text())
assert E["schema"] == "kai.benchmarks/1" and E["section"] == "geomechanics"
B = {b["id"]: b for b in E["benchmarks"]}
checked = 0
def ok(m):
    return (m["limit"][0] <= m["value"] <= m["limit"][1]) if m["kind"] == "range" else abs(m["value"]) <= m["limit"]
for b in E["benchmarks"]:
    for m in b["metrics"]:
        assert ok(m) == m["pass"], (b["id"], m["label"]); checked += 1
    assert b["pass"] == all(m["pass"] for m in b["metrics"])
assert E["summary"]["passed"] == sum(b["pass"] for b in E["benchmarks"])
print(E["summary"])"""),
("md", "## Terzaghi, Mandel: the exact curves the engine was scored against"),
("code", """T = B["gm_terzaghi"]
inp = T["inputs"]
for prof in T["curves"]["p_profiles"]:
    for z, ex in zip(prof["z_over_H"], prof["exact"]):
        assert abs(gt.terzaghi_p(z, prof["Tv"], 1, 1) - ex) < 2e-5; checked += 1
for Tv, ex in zip(T["curves"]["U"]["Tv"], T["curves"]["U"]["exact"]):
    assert abs(gt.terzaghi_U(Tv, 1, 1) - ex) < 2e-5; checked += 1
M = B["gm_mandel"]
for ts, ex in zip(M["curves"]["centre_pressure"]["t_star"][::10], M["curves"]["centre_pressure"]["exact"][::10]):
    assert abs(gt.mandel_p0(ts, M["inputs"]["nu"]) - ex) < 2e-5; checked += 1
assert M["result"]["peak_sim"] > 1 and abs(M["result"]["peak_sim"] - M["result"]["peak_exact"]) <= 0.02
c = M["curves"]["centre_pressure"]
plt.plot(c["t_star"], c["exact"], color="#26292e", label="Mandel (exact)"); plt.plot(c["t_star"], c["kai"], "--", color="#c9a227", label="OpenGeoSys (KAI)")
plt.xscale("log"); plt.xlabel("c t / a²"); plt.ylabel("p / p0 at the centre"); plt.legend(); plt.savefig("figures/mandel.png"); plt.show()"""),
("md", "## Geertsma, the cooled cylinder, the fault outside a depleting reservoir"),
("code", """G = B["gm_geertsma"]; gi = G["inputs"]
ax = gt.geertsma_axis(gi["R"], gi["D"], gi["h"], gi["dp"], gi["E"], gi["nu"], gi["biot"])
assert abs(ax - G["result"]["rows"][0]["uz_exact_m"]) < 1e-12; checked += 1
assert abs(G["result"]["rows"][0]["uz_sim_m"] / ax - 1) <= 0.03; checked += 1
C_ = B["gm_thermoelastic"]; ci = C_["inputs"]
for row in C_["result"]["rows"]:
    rr, tt = gt.cylinder(row["r_over_a"], ci["E"], ci["nu"], ci["alpha"], ci["dT"])
    assert abs(rr - row["srr_exact"]) < 1e-6 and abs(tt - row["stt_exact"]) < 1e-6; checked += 2
F = B["gm_fault_stress"]
print("fault ΔCFS (MPa), KAI vs exact:", F["curves"]["fault"]["dcfs_kai_mpa"], F["curves"]["fault"]["dcfs_exact_mpa"])"""),
("md", "## McGarr (2014): the bound on the paper's 18 cases"),
("code", """rows = B["gm_mcgarr"]["result"]["rows"]
assert len(rows) == 18
for r in rows:
    assert abs(gt.mcgarr_mw(r["volume_m3"]) - r["bound_mw"]) < 1e-5; checked += 1
    assert (r["m0_max_nm"] <= 3e10 * r["volume_m3"]) == r["at_or_below"]
print("every case at or below the bound:", all(r["at_or_below"] for r in rows))"""),
("md", "## Utah FORGE: the bound and the seismogenic index against the recorded seismicity (a comparison, not a validation)"),
("code", """FG = E["forge_seismicity"]
SRC = {"gdr1399": ("https://gdr.openei.org/files/1399/4_2022_16A_seismic.zip", "88a1c88a357a72a569f0c21c5202b1f1e62ffa0ce203ef2a2db3bfaec70c7f66"),
       "gdr1674": ("https://gdr.openei.org/files/1674/GES16Aand16BStimulationMonitoringApril2024.zip", "aec76c9b9c3be89f2ab5ba145311732c0f126a679d43f35a14f3e7e8773766c7")}
def get(k):
    p = pathlib.Path(f".cache/{k}.zip"); p.parent.mkdir(exist_ok=True)
    if not p.exists(): p.write_bytes(urllib.request.urlopen(SRC[k][0], timeout=300).read())
    b = p.read_bytes(); assert hashlib.sha256(b).hexdigest() == SRC[k][1]; return zipfile.ZipFile(io.BytesIO(b))
def mags(rows):
    out, hdr = [], None
    for r in rows:
        c = [("" if x is None else str(x)).strip() for x in r]
        if hdr is None:
            if c and c[0] == "Source" and "MomMag" in c: hdr = {x: i for i, x in enumerate(c)}
            continue
        try:
            if "Status" in hdr and c[hdr["Status"]] not in ("2", "2.0"): continue
            out.append(float(c[hdr["MomMag"]]))
        except (ValueError, IndexError): pass
    return out
import openpyxl
z = get("gdr1399"); m22 = []
for n in sorted(z.namelist()):
    if n.endswith(".xlsx"): m22 += mags(openpyxl.load_workbook(io.BytesIO(z.read(n)), read_only=True).active.iter_rows(values_only=True))
z = get("gdr1674"); m24 = []
for n in sorted(z.namelist()):
    base = n.rsplit("/", 1)[-1]
    if base.endswith(".csv") and "Stage" in base and "Post Stim" not in base: m24 += mags(csv.reader(io.StringIO(z.read(n).decode("utf-8", "replace"))))
m22, m24 = np.array(m22), np.array(m24)
c22, c24 = FG["campaigns"]
assert len(m22) == c22["events"] and len(m24) == c24["events"] and m22.max() == c22["m_max"] and m24.max() == c24["m_max"]; checked += 4
for c in (c22, c24):
    assert abs(gt.mcgarr_mw(c["volume_m3"]) - c["mcgarr_mw"]) < 1e-9 and c["bound_holds"]; checked += 1
def mc_maxc(m):
    v, n = np.unique(np.round(np.round(m / 0.1) * 0.1, 6), return_counts=True); return v[n.argmax()] + 0.2
def b_ml(m, mc): mm = m[m >= mc - 1e-9]; return math.log10(math.e) / (mm.mean() - (mc - 0.005)), len(mm)
gr = FG["gutenberg_richter"]
for y, m in (("2022", m22), ("2024", m24)):
    mc = mc_maxc(m); b, n = b_ml(m, mc)
    assert abs(mc - gr[y]["mc"]) < 1e-9 and abs(b - gr[y]["b"]) < 1e-9 and n == gr[y]["n"]; checked += 3
si = FG["seismogenic_index"]
sig = math.log10(gr["2022"]["n"]) - math.log10(c22["volume_m3"]) + gr["2022"]["b"] * gr["2022"]["mc"]
pred = c24["volume_m3"] * 10 ** (sig - gr["2022"]["b"] * gr["2024"]["mc"])
assert abs(sig - si["sigma_2022"]) < 1e-9 and abs(pred - si["predicted_2024_at_or_above_mc2024"]) < 1e-6; checked += 2
print(f"Σ(2022) = {sig:.2f}; predicted {pred:.0f} events for 2024 against {si['observed_2024']} recorded: ratio {pred / si['observed_2024']:.2f}")
print("FORGE checks:", [(c["label"], c["pass"]) for c in FG["checks"]])
for y, m, col in (("2022", m22, "#2a78d6"), ("2024", m24, "#c9a227")):
    g = np.arange(m.min(), m.max() + 0.1, 0.1); plt.semilogy(g, [(m >= x).sum() for x in g], ".", color=col, label=y)
    plt.axvline(FG["campaigns"][0 if y == "2022" else 1]["mcgarr_mw"], color=col, ls=":")
plt.xlabel("magnitude (GES MomMag); dotted: McGarr bound"); plt.ylabel("events at or above"); plt.legend(); plt.savefig("figures/forge_seismicity.png"); plt.show()"""),
("md", "## Follow-ups (29 Nov 2026): the caprock with SHmax and Shmin apart, a first stress–permeability step, and the site's own early stage at FORGE"),
("code", """CP = B["gm_caprock"]; ci = CP["inputs"]; ch = ci["change_rr_tt_zz_rz"]
for row in CP["result"]["rows"]:
    # the hand calculation re-done here by eigenvalues (the engine's rows are closed-form Mohr circles)
    th = {"no change, radial along SHmax": 0, "radial at 45° from SHmax, no r–z shear": 45}.get(row["case"], 90 if "90°" in row["case"] else 0)
    d = (0, 0, 0, 0) if row["case"].startswith("no change") else (ch[0], ch[1], ch[2], 0 if "no r–z" in row["case"] else ch[3])
    sm, tm = gt.mohr_coulomb(gt.caprock_principal(ci["sv"], ci["sH"], ci["sh"], ci["pp"], th, *d), ci["cohesion"], ci["friction"], ci["tensile"])
    assert abs(sm - row["hand"]["shear"]) < 1e-9 and abs(tm - row["hand"]["tensile"]) < 1e-9, row["case"]; checked += 2
assert CP["pass"]
sw = CP["curves"]["sweep"]
assert min(sw["shear_margin_mpa"]) == CP["result"]["smallest"]["shear_margin_mpa"] or abs(min(sw["shear_margin_mpa"]) - CP["result"]["smallest"]["shear_margin_mpa"]) < 1e-5; checked += 1
print("caprock: smallest shear margin", round(CP["result"]["smallest"]["shear_margin_mpa"], 3), "MPa with SHmax and Shmin apart;",
      round(CP["result"]["mean_stress"]["shear_margin_mpa"], 3), "MPa with their mean")
TW = B["gm_twoway_1d"]; ti = TW["inputs"]; cv = TW["curves"]["pressure"]
ga = ti["gamma_per_pa"] * ti["alpha"]
for x, ex in zip(cv["x_over_l"], cv["exact"]):
    assert abs(gt.kirchhoff_1d(x, ga, ti["p_in_pa"], ti["p_out_pa"]) / 1e6 / ex - 1) < 1e-5; checked += 1   # file rounded to 6 significant digits
assert TW["pass"]
print("two-way first step: the fixed-stress loop matches the exact 1-D answer; two-way coupling stays 'not modelled'")
SE = FG["site_early_stage"]
z = get("gdr1399"); by = {}
for n in sorted(z.namelist()):
    if n.endswith(".xlsx"):
        by[int(n.split("Stage")[1].split(".")[0])] = np.array(mags(openpyxl.load_workbook(io.BytesIO(z.read(n)), read_only=True).active.iter_rows(values_only=True)))
BBL = {1: 4261, 2: 2777, 3: 3016}; M3 = 0.158987294928
for sp in SE["splits"]:
    me = np.concatenate([by[i] for i in sp["early_stages"]]); ml = np.concatenate([by[i] for i in sp["later_stages"]])
    mce, mcl = mc_maxc(me), mc_maxc(ml); b, n = b_ml(me, mce)
    sig = math.log10(n) - math.log10(sum(BBL[i] for i in sp["early_stages"]) * M3) + b * mce
    mstar = max(mce, mcl)
    pred = sum(BBL[i] for i in sp["later_stages"]) * M3 * 10 ** (sig - b * mstar)
    obs = int((ml >= mstar - 1e-9).sum())
    assert abs(sig - sp["sigma"]) < 1e-9 and abs(pred - sp["predicted"]) < 1e-6 and obs == sp["observed"]; checked += 3
    assert sp["pass"] == (1 / 3 <= pred / obs <= 3); checked += 1
    print(f"stages {sp['early_stages']} → {sp['later_stages']}: predicted {pred:.0f}, recorded {obs}, ratio {pred / obs:.2f}", "pass" if sp["pass"] else "FAIL")
assert SE["pass"] == all(sp["pass"] for sp in SE["splits"])
print("site early-stage check:", "passes" if SE["pass"] else "fails (shown as it is)")"""),
("code", """print(f"{checked} numbers checked; every benchmark pass flag follows its rule.")"""),
]

n = nbf.v4.new_notebook()
n.cells = [nbf.v4.new_markdown_cell(s) if k == "md" else nbf.v4.new_code_cell(s) for k, s in C]
n.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(n, "01_geomech_benchmarks.ipynb")
