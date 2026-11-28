"""Writes 01_co2_benchmarks.ipynb (run: python make_notebook.py; then execute it with nbconvert)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
nb.cells = [
md("""# CO₂ storage: KAI's benchmarks, checked in the open

KAI-GeoEnergy's CO₂ storage tools are **in build**. Before they are offered as more than a preview they are scored
against published answers, with pass rules written down **before** the runs (kai-engine `docs/co2/BENCHMARK_RULES.md`).
This notebook checks every number KAI publishes about them:

1. **CO₂ properties**: KAI's density and viscosity table against 24 points from NIST's WebBook (rule: within 1 %).
2. **Capacity**: the Utsira and Skade aquifer of the Norwegian CO₂ Storage Atlas (rule: within 0.5 % of 15.77 Gt).
3. **SPE11B**: KAI's run (open-DARTS) against every published SPE11B submission, re-read here from DaRUS
   (rule: eight quantities inside the submissions' P10–P90).
4. **Reference case**: a synthetic aquifer (KAI-made, not a real site) with plume, pressure and trapping as P10–P90.

The model results are simulated by the KAI engine (not open source); this notebook only checks them."""),
code("""import json, numpy as np, matplotlib.pyplot as plt
from co2_tools import spe11b_csv, read_series, sha256, value_at
B = json.load(open("results/co2_benchmarks.json"))
R = json.load(open("results/co2_reference_case.json"))
print(B["rules"])"""),
md("## 1. CO₂ density and viscosity against NIST"),
code("""rows = B["eos"]["points"]
err_r = [r["kai_rho"] / r["nist_rho"] - 1 for r in rows]
err_m = [r["kai_mu_upa_s"] / r["nist_mu_upa_s"] - 1 for r in rows]
worst = max(max(map(abs, err_r)), max(map(abs, err_m)))
print(f"{len(rows)} points, largest difference {worst * 100:.4f} %")
assert len(rows) == 24 and worst < 0.01 and B["eos"]["pass"]
assert abs(worst - B["eos"]["max_abs_error"]) < 1e-4"""),
md("## 2. Capacity: Utsira and Skade (CO₂ Storage Atlas Norwegian North Sea, NPD 2011, p. 62)"),
code("""c = B["capacity"]
gt = c["inputs"]["pore_volume_rm3"] * c["inputs"]["storage_efficiency"] * c["inputs"]["density_t_rm3"] / 1e9
print(f"atlas inputs give {gt:.3f} Gt; KAI {c['kai_gt']} Gt; published {c['published_gt']} Gt")
assert abs(gt - c["kai_gt"]) < 0.01 and abs(c["kai_gt"] / c["published_gt"] - 1) < 0.005 and c["pass"]"""),
md("""## 3. SPE11B against the published submissions

Each submission's `spe11b_time_series.csv` is read from its zip on DaRUS (CC BY 4.0) and checked against the SHA-256 KAI
recorded. The submissions' P10 / P50 / P90 at each time are worked out again here."""),
code("""S = B["spe11b"]
files = [f for f in S["participants"]["files"] if f["group"] not in S["participants"]["excluded"]]
series = {}
for f in files:
    raw = spe11b_csv(f["id"], f["group"])
    assert sha256(raw) == f["csv_sha256"], f["group"]
    series[f["group"]] = read_series(raw)
print(len(series), "submissions read; left out:", list(S["participants"]["excluded"]))"""),
code("""ok_band = ok_range = 0
for r in S["score"]["rows"]:
    col = {"p1_50": "p1", "p2_50": "p2", "mobA_50": "mobA", "dissA_50": "dissA", "mobA_1000": "mobA",
           "immA_1000": "immA", "dissA_1000": "dissA", "sealTot_1000": "sealTot"}[r["key"]]
    v = np.array([value_at(d, col, r["t_years"]) for d in series.values()])
    for q in (10, 50, 90):
        assert np.isclose(np.percentile(v, q), r[f"p{q}"], rtol=1e-6), (r["key"], q)
    inb = r["p10"] <= r["kai"] <= r["p90"]; inr = r["min"] <= r["kai"] <= r["max"]
    assert inb == r["in_p10_p90"] and inr == r["in_min_max"]
    ok_band += inb; ok_range += inr
    print(f'{r["label"]:48s} KAI {r["kai"]:.4g}   P10–P90 {r["p10"]:.4g}–{r["p90"]:.4g}   {"inside" if inb else "OUTSIDE"}')
verdict = "pass" if ok_band == 8 else "partial" if ok_band >= 6 and ok_range == 8 else "fail"
print(f"{ok_band}/8 inside P10–P90, {ok_range}/8 inside min–max: {verdict}")
assert verdict == S["score"]["verdict"]"""),
code("""cv = S["curves"]; t = np.array(cv["t_years"])
fig, ax = plt.subplots(1, 3, figsize=(13, 3.6))
for a, (k, lab, sc) in zip(ax, [("p1", "Pressure at POP1 (MPa)", 1e-6), ("mobA", "Mobile CO₂ in Box A (kt)", 1e-6), ("dissA", "Dissolved CO₂ in Box A (kt)", 1e-6)]):
    a.fill_between(t, np.array(cv[k]["p10"]) * sc, np.array(cv[k]["p90"]) * sc, alpha=.25, label="submissions P10–P90")
    a.plot(t, np.array(cv[k]["p50"]) * sc, "--", label="submissions P50"); a.plot(t, np.array(cv[k]["kai"]) * sc, "k", label="KAI")
    a.set_xscale("symlog", linthresh=10); a.set_xlabel("years"); a.set_title(lab)
ax[0].legend(fontsize=8); fig.tight_layout(); fig.savefig("figures/spe11b_vs_submissions.png", dpi=120)"""),
md("""Where KAI falls outside: the run uses 50 m cells (168 × 24), much coarser than most submissions. Coarse cells mix the
CO₂ into more brine, so too much dissolves early and too little stays mobile at 50 years. The rule was set before the
run and is not loosened: **SPE11B did not pass, and CO₂ storage stays "In build"**. A finer run is the next step."""),
md("## 4. Reference case: a synthetic saline aquifer (KAI-made, not a real site)"),
code("""last = -1
print(f'{R["injected_t"][last] / 1e6:.2f} Mt injected; {R["members"]} members; mass balance within {R["mass_balance_error"] * 100:.2f} %')
assert R["mass_balance_error"] < 0.02 and R["plume_at_edge_members"] == 0
for k in ("plume_area_km2", "plume_reach_km", "dp_caprock_bar"):
    b = R[k]; assert all(a <= m + 1e-9 <= c + 2e-9 for a, m, c in zip(b["p10"], b["p50"], b["p90"]))
    print(f'{k:16s} at {R["t_years"][last]:.0f} y: P50 {b["p50"][last]}  (P10–P90 {b["p10"][last]}–{b["p90"][last]})')
tot = sum(R["trapping_share"][k]["p50"][last] for k in ("mobile", "residual", "dissolved"))
assert abs(tot - 1) < 0.05 and R["leakage"]["level"] == "green"
fig, ax = plt.subplots(1, 2, figsize=(10, 3.4)); t = np.array(R["t_years"])
for a, k, lab in ((ax[0], "plume_area_km2", "Plume footprint (km²)"), (ax[1], "dp_caprock_bar", "Pressure rise under the caprock (bar)")):
    a.fill_between(t, R[k]["p10"], R[k]["p90"], alpha=.3); a.plot(t, R[k]["p50"]); a.set_xscale("log"); a.set_xlabel("years"); a.set_title(lab)
fig.tight_layout(); fig.savefig("figures/reference_case.png", dpi=120)"""),
]
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "01_co2_benchmarks.ipynb")
