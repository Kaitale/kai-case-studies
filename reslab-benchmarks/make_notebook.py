"""Builds 01_benchmarks.ipynb (run: python make_notebook.py, then execute it, e.g. with .github/run_notebooks.py).

The notebook reads results/reslab_benchmarks.json (the KAI engine's own benchmark run, schema kai.benchmarks/1),
recomputes every exact answer it can with bench_tools.py (NumPy and SciPy only), and stops if any published number in
the file disagrees with the recomputation, with its own pass rule, or with the scoreboard."""
import nbformat as nbf


def nb(cells):
    n = nbf.v4.new_notebook()
    n.cells = [nbf.v4.new_markdown_cell(c[1]) if c[0] == "md" else nbf.v4.new_code_cell(c[1]) for c in cells]
    n.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    return n


SETUP = r"""import json, math, pathlib, hashlib, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import bench_tools as bt
warnings.filterwarnings("ignore")
plt.rcParams.update({"figure.dpi": 110, "axes.grid": False, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "legend.frameon": False, "savefig.bbox": "tight", "savefig.facecolor": "white"})
GOLD, CHARCOAL, BLUE, GREY, RED = "#c9a227", "#26292e", "#2a78d6", "#8a8f98", "#b91c1c"     # KAI energy palette
pathlib.Path("figures").mkdir(exist_ok=True)
raw = pathlib.Path("results/reslab_benchmarks.json").read_bytes()
E = json.loads(raw)
assert E["schema"] == "kai.benchmarks/1"
B = {b["id"]: b for b in E["benchmarks"]}
YEAR = bt.YEAR
checked = []                                     # every number this notebook asserts, for the summary at the end

def same(label, published, recomputed, tol, rel=False):
    # assert that a published number equals its recomputation (absolute or relative tolerance)
    err = abs(published - recomputed) / (abs(recomputed) if rel else 1.0)
    assert err <= tol, f"{label}: published {published}, recomputed {recomputed} (difference {err:.3g} > {tol})"
    checked.append({"number": label, "published": published, "recomputed": recomputed})

def metric(bid, i):
    return B[bid]["metrics"][i]["value"]

print(E["label"])
print("generated", E["generated"], "· engine commit", (E["engine"]["commit"] or "?")[:10], "· sha256", hashlib.sha256(raw).hexdigest()[:16], "…")
s = E["summary"]
print(f"{s['passed']} of {s['benchmarks']} benchmarks pass ({s['exact_passed']} of {s['exact_answers']} exact answers); known failures: {s['known_failures']}")"""

SCORE = r"""# the scoreboard: every metric against its rule (set before running), and the pass flags must follow from them
rows = []
for b in E["benchmarks"]:
    for m in b["metrics"]:
        lim = m["limit"]
        ok = (lim[0] <= m["value"] <= lim[1]) if m["kind"] == "range" else (abs(m["value"]) <= lim)
        assert ok == m["pass"], (b["id"], m["label"])
        rows.append({"benchmark": b["name"], "check": m["label"], "result": m["value"], "limit": lim, "unit": m["unit"], "pass": m["pass"]})
    assert b["pass"] == all(m["pass"] for m in b["metrics"]) and b["metrics"], b["id"]
assert s["passed"] == sum(b["pass"] for b in E["benchmarks"]) and s["benchmarks"] == len(E["benchmarks"])
assert s["exact_answers"] == sum(b["exact_answer"] for b in E["benchmarks"])
# the Reservoir Lab (hot water) benchmarks must all pass; the two-phase group (phase 8, In build) is shown with its
# failures in ../geothermal-two-phase (rules set before running, never loosened)
A = [b for b in E["benchmarks"] if b.get("group") != "two_phase"]
assert sum(b["exact_answer"] for b in A) == 6
assert len(A) == 9 and all(b["pass"] for b in A), "a Reservoir Lab benchmark failed its pre-set rule"
TP = [b for b in E["benchmarks"] if b.get("group") == "two_phase"]
print(f"two-phase group (in build): {sum(b['pass'] for b in TP)} of {len(TP)} pass")
pd.set_option("display.max_colwidth", 70)
pd.DataFrame(rows)"""

LAU = r"""b, I = B["lauwerier"], B["lauwerier"]["inputs"]
c = b["curves"]["theta_vs_time"]
args = dict(u=I["darcy_flux_m_s"], h=I["aquifer_m"], rho_c_aquifer=I["rho_c_aquifer"], rho_c_water=I["rho_c_water"],
            lam_rock=I["lam_rock"], rho_c_rock=I["rho_c_rock"])
t = np.array(c["t_years"]) * YEAR
ana = bt.lauwerier(c["x_m"], t, **args)
same("Lauwerier: analytical curve in the file", max(abs(np.array(c["analytical"]) - bt.lauwerier(c["x_m"], np.array(c["analytical_t_years"]) * YEAR, **args))), 0.0, 1e-4)
same("Lauwerier: max |Δθ| at 100 m", metric("lauwerier", 0), float(np.max(np.abs(np.array(c["kai"]) - ana))), 5e-5)
t50 = bt.lauwerier_time(0.5, c["x_m"], **args) / YEAR
same("Lauwerier: analytical time of θ = 0.5, years", b["result"]["t50_years_analytical"], t50, 1e-5, rel=True)
same("Lauwerier: KAI time of θ = 0.5 vs analytical", metric("lauwerier", 1), b["result"]["t50_years_kai"] / t50 - 1, 1e-4)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(c["analytical_t_years"], c["analytical"], color=CHARCOAL, lw=1.5, label="Lauwerier (1955), exact")
ax.plot(c["t_years"], c["kai"], "o", ms=4, color=GOLD, label="KAI Reservoir Lab")
ax.set(xlabel="years of injection", ylabel="θ = cooling / (T0 − T_inj)", title="Heat into one aquifer between conducting rock, 100 m from the injector")
ax.legend(); fig.savefig("figures/lauwerier.png"); plt.show()"""

GWO = r"""b, I = B["gwo_parallel_fractures"], B["gwo_parallel_fractures"]["inputs"]
fig, ax = plt.subplots(figsize=(7, 3.6))
for i, (key, col) in enumerate((("theta_vs_time_101m", GOLD), ("theta_vs_time_199m", BLUE))):
    c = b["curves"][key]
    f = lambda tt: bt.parallel_fractures(c["x_m"], np.array(tt) * YEAR, I["velocity_m_s"], I["aperture_m"], I["spacing_m"], I["lam_rock"], I["rho_c_rock"], I["rho_c_water"])
    same(f"GWO: analytical curve in the file at {c['x_m']:.0f} m", float(np.max(np.abs(np.array(c["analytical"]) - f(c["analytical_t_years"])))), 0.0, 1e-4)
    same(f"GWO: max |Δθ| at {c['x_m']:.0f} m", metric("gwo_parallel_fractures", i), float(np.max(np.abs(np.array(c["kai"]) - f(c["t_years"])))), 5e-5)
    assert max(c["analytical"]) > 0.5           # the front has arrived: not a comparison of 0 with 0
    ax.plot(c["analytical_t_years"], c["analytical"], color=col, lw=1.5, label=f"exact, {c['x_m']:.0f} m")
    ax.plot(c["t_years"], c["kai"], "o", ms=4, color=col, mfc="white", label=f"KAI dual continuum, {c['x_m']:.0f} m")
# the wide-spacing limit of the same solution is Lauwerier's single fracture
tt = np.linspace(0.1, 6, 12) * YEAR
lw = bt.lauwerier(101.0, tt, u=I["velocity_m_s"], h=I["aperture_m"], rho_c_aquifer=I["rho_c_water"], rho_c_water=I["rho_c_water"], lam_rock=I["lam_rock"], rho_c_rock=I["rho_c_rock"])
gw = bt.parallel_fractures(101.0, tt, I["velocity_m_s"], I["aperture_m"], 1e5, I["lam_rock"], I["rho_c_rock"], I["rho_c_water"])
assert np.max(np.abs(lw - gw)) < 2e-3
ax.set(xlabel="years of injection", ylabel="θ", title=f"Parallel fractures {I['spacing_m']:.0f} m apart: the rock blocks run out of heat")
ax.legend(fontsize=8); fig.savefig("figures/gwo_parallel_fractures.png"); plt.show()
print("heat balance misclosure:", metric("gwo_parallel_fractures", 2))"""

ANI = r"""b = B["anisotropic_doublet"]; c = b["curves"]["breakthrough_vs_cell"]
ratio = c["cells_m"][0] / c["cells_m"][1]
for sch in ("full", "diagonal"):
    r = bt.richardson(c[sch]["years"], ratio)
    same(f"anisotropic doublet: {sch} Richardson value, years", c[sch]["richardson"], r["converged"], 1e-4, rel=True)
    key = "full_converged_vs_exact" if sch == "full" else "diagonal_converged_vs_exact"
    same(f"anisotropic doublet: {sch} converged vs exact", b["result"][key], r["converged"] / c["exact_years"] - 1, 1e-4)
same("anisotropic doublet: scored metric", metric("anisotropic_doublet", 0), b["result"]["full_converged_vs_exact"], 1e-9)
assert b["result"]["diagonal_converged_vs_exact"] < -0.25          # diagonal-only is far off, as stated
fig, ax = plt.subplots(figsize=(7, 3.6))
for sch, col, lab in (("full", GOLD, "full tensor"), ("diagonal", GREY, "diagonal only")):
    ax.plot(c["cells_m"], c[sch]["years"], "o-", color=col, label=lab)
    ax.errorbar([c["cells_m"][-1] / 2], [c[sch]["richardson"]], yerr=[c[sch]["gci_years"]], fmt="s", color=col, capsize=3)
ax.axhline(c["exact_years"], color=CHARCOAL, ls="--", lw=1, label="exact")
ax.set(xscale="log", xlabel="cell size, m (squares at half the finest: Richardson value ± GCI)", ylabel="5 % breakthrough, years",
       title="Tilted permeability: the cross terms move the cold front")
ax.set_xticks(c["cells_m"], [f"{x:g}" for x in c["cells_m"]]); ax.minorticks_off()
ax.invert_xaxis(); ax.legend(); fig.savefig("figures/anisotropic_doublet.png"); plt.show()"""

SPE = r"""b = B["spe10_near_well"]; c = b["curves"]["rate_error_by_method"]
for L in c["layers"]:
    m = dict(zip(c["methods"], c["error"][L]))
    i = c["layers"].index(L)
    same(f"SPE10 layer {L}: global + near-well error", metric("spe10_near_well", 2 * i), m["global T + near-well"], 1e-9)
    same(f"SPE10 layer {L}: local + near-well error", metric("spe10_near_well", 2 * i + 1), m["local T + near-well"], 1e-9)
    assert min(abs(v) for k, v in m.items() if "near-well" not in k) > 0.15     # every old method misses by more than 15 %
old = [v for L in c["layers"] for k, v in zip(c["methods"], c["error"][L]) if "near-well" not in k]
same("SPE10: old methods, smallest error", b["result"]["old_methods_range"][0], min(old), 1e-9)
same("SPE10: old methods, largest error", b["result"]["old_methods_range"][1], max(old), 1e-9)
fig, ax = plt.subplots(figsize=(7.5, 3.8))
y = np.arange(len(c["methods"]))
for j, (L, col) in enumerate(zip(c["layers"], (GOLD, BLUE))):
    ax.barh(y + (j - 0.5) * 0.38, np.array(c["error"][L]) * 100, height=0.36, color=col, label=f"layer {L}")
ax.set_yticks(y, c["methods"]); ax.axvline(0, color=CHARCOAL, lw=0.8)
ax.set(xscale="symlog", xlabel="well-pair rate error against the fine model, % (symmetric log scale)", title="SPE10 channelled layers, 5 × 5 coarsening")
ax.legend(); fig.savefig("figures/spe10_near_well.png"); plt.show()
print("SPE10 data are not in this repository (no stated open licence): the engine fetched them at run time, sha256", b["result"]["spe10_sha256"][:16], "…")"""

DARTS = r"""b = B["open_darts"]; c = b["curves"]["produced_T"]; r = b["result"]
same("open-DARTS: breakthrough ratio − 1", metric("open_darts", 0), r["breakthrough_years"]["kai"] / r["breakthrough_years"]["open_darts"] - 1, 1e-5)
same("open-DARTS: pressure difference ratio − 1", metric("open_darts", 2), r["dp_mpa"]["kai"] / r["dp_mpa"]["open_darts"] - 1, 1e-4)
dT = np.abs(np.array(c["kai"]) - np.array(c["open_darts"]))
assert dT.max() <= b["rule_values"]["T_abs_c"]
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(c["t_years"], c["open_darts"], color=CHARCOAL, lw=2, label="open-DARTS 2.1.0")
ax.plot(c["t_years"], c["kai"], "--", color=GOLD, lw=2, label="KAI Reservoir Lab")
ax.set(xlabel="years", ylabel="produced temperature, °C", title=f"3-D doublet, two simulators (largest gap on these times {dT.max():.2f} °C)")
ax.legend(); fig.savefig("figures/open_darts.png"); plt.show()"""

THEIS = r"""b, I = B["theis_thiem_peaceman"], B["theis_thiem_peaceman"]["inputs"]; c = b["curves"]["theis_drawdown_vs_r"]
r_m = np.array(c["r_m"])
ana = bt.theis(r_m, I["t_s"], I["rate_m3_s"], I["transmissivity_m3_pa_s"], I["storativity_per_pa"]) / 1e3
same("Theis: analytical curve in the file", float(np.max(np.abs(ana / np.array(c["analytical_kpa"]) - 1))), 0.0, 1e-4)
for i, r in enumerate((50.0, 100.0, 200.0)):
    k = list(r_m).index(r)
    same(f"Theis drawdown error at {r:.0f} m", metric("theis_thiem_peaceman", i), c["kai_kpa"][k] / ana[k] - 1, 2e-4)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(r_m, ana, color=CHARCOAL, lw=1.5, label="Theis (1935), exact")
ax.plot(r_m, c["kai_kpa"], "o", ms=4, color=GOLD, label="KAI Reservoir Lab")
ax.set(xscale="log", xlabel="distance from the well, m", ylabel="pressure drop, kPa", title=f"Pumped well after {c['t_hours']:.0f} hours")
ax.legend(); fig.savefig("figures/theis.png"); plt.show()"""

WB = r"""b = B["wellbore"]; c = b["curves"]["producer_T_vs_depth"]
gap = float(np.max(np.abs(np.array(c["kai_c"]) - np.array(c["ramey_c"]))))
assert gap <= metric("wellbore", 1) + 1e-6 and gap <= b["rule_values"]["ramey_abs_c"]
fig, ax = plt.subplots(figsize=(5, 4.5))
ax.plot(c["formation_c"], c["md_m"], color=GREY, lw=1, label="rock (geotherm)")
ax.plot(c["ramey_c"], c["md_m"], color=CHARCOAL, lw=1.5, label="Ramey (1962), exact")
ax.plot(c["kai_c"], c["md_m"], "o", ms=4, color=GOLD, label="KAI wellbore model")
ax.invert_yaxis(); ax.set(xlabel="°C", ylabel="depth along the well, m", title="Hot water cooling on its way up")
ax.legend(); fig.savefig("figures/wellbore.png"); plt.show()
print("In this case the integrator reproduces Ramey's closed form to rounding; the check guards the implementation.")"""

GS = r"""b, I = B["gringarten_sauty"], B["gringarten_sauty"]["inputs"]; c = b["curves"]["breakthrough_vs_cell"]
ex = bt.doublet_streamline_time(0.05 * math.pi, I["spacing_m"], I["thickness_m"], I["rate_m3_s"], I["rho_c_aquifer"], I["rho_c_water"]) / YEAR
same("isolated doublet: exact 5 % breakthrough, years", c["exact_years"], ex, 1e-5, rel=True)
fa = bt.doublet_first_arrival(I["spacing_m"], I["thickness_m"], I["rate_m3_s"], I["rho_c_aquifer"], I["rho_c_water"]) / YEAR
same("isolated doublet: Gringarten–Sauty first arrival, years", b["result"]["first_arrival_years"], fa, 1e-5, rel=True)
ratio = c["cells_m"][0] / c["cells_m"][1]
for sch in ("upwind", "tvd_van_leer"):
    r = bt.richardson(c[sch]["years"], ratio)
    same(f"isolated doublet: {sch} Richardson value", c[sch]["richardson"], r["converged"], 1e-4, rel=True)
    same(f"isolated doublet: {sch} converged vs exact", c[sch]["converged_vs_exact"], r["converged"] / ex - 1, 1e-4)
same("isolated doublet: scored TVD metric", metric("gringarten_sauty", 0), c["tvd_van_leer"]["converged_vs_exact"], 1e-9)
D = I["doublet20"]
tg = bt.doublet_first_arrival(D["spacing_m"], D["thickness_m"], D["rate_m3_s"], D["rho_c_aquifer"], D["rho_c_water"]) / YEAR
same("20 m doublet: Gringarten–Sauty time, years", b["result"]["gringarten_sauty_years"], tg, 1e-5, rel=True)
same("20 m doublet: 5 % drop / first arrival", metric("gringarten_sauty", 1), b["result"]["upwind20_years"] / tg, 1e-4, rel=True)
fig, ax = plt.subplots(figsize=(7, 3.6))
for sch, col, lab in (("upwind", GREY, "first-order upwind"), ("tvd_van_leer", GOLD, "TVD van Leer")):
    ax.plot(c["cells_m"], c[sch]["years"], "o-", color=col, label=lab)
    ax.errorbar([c["cells_m"][-1] / 2], [c[sch]["richardson"]], yerr=[c[sch]["gci_years"]], fmt="s", color=col, capsize=3)
ax.axhline(ex, color=CHARCOAL, ls="--", lw=1, label="exact (streamline solution)")
ax.set(xscale="log", xlabel="cell size, m", ylabel="5 % breakthrough, years", title="Coarse cells bring the cold front early")
ax.set_xticks(c["cells_m"], [f"{x:g}" for x in c["cells_m"]]); ax.minorticks_off()
ax.invert_xaxis(); ax.legend(); fig.savefig("figures/gringarten_sauty.png"); plt.show()"""

FORGE = r"""b = B["forge_58_32"]; c = b["curves"]["T_vs_depth"]
d, Tl, Tm = (np.array(c[k]) for k in ("depth_m", "log_c", "model_c"))
# the log in the file is the public 58-32 log (GDR 1101), the same one notebook 1 of the FORGE case uses
lg = pd.read_csv("../usa-utah-forge-geothermal/data/well_58_32_log_2018.csv")
same("FORGE 58-32: log values in the file vs the case's data", float(np.max(np.abs(np.interp(d, lg.depth_m, lg.T_c) - Tl))), 0.0, 0.05)
rmse_sub = float(np.sqrt(np.mean((Tm - Tl) ** 2)))
same("FORGE 58-32: RMSE (every 10 m) vs the curve's points", metric("forge_58_32", 0), rmse_sub, 0.3)
same("FORGE 58-32: RMSE reported twice", b["result"]["rmse_c"], metric("forge_58_32", 0), 1e-9)
fig, ax = plt.subplots(figsize=(5, 4.5))
ax.plot(Tl, d, color=CHARCOAL, lw=1.5, label="58-32 log, 8 Nov 2018")
ax.plot(Tm, d, "--", color=GOLD, lw=2, label="FORGE 3-D model (GDR 1205)")
ax.invert_yaxis(); ax.set(xlabel="°C", ylabel="depth, m", title=f"RMSE {b['result']['rmse_c']:.1f} °C, {b['result']['compared_depth_m'][0]:.0f}–{b['result']['compared_depth_m'][1]:.0f} m")
ax.legend(); fig.savefig("figures/forge_58_32.png"); plt.show()"""

FAIL = r"""k = E["known_failures"]; assert [x["id"] for x in k] == ["front_correction"]
F = k[0]
assert F["pass"] is False and F["rerun"] is False
# the same verdict as in the FORGE case's own phase 5 file (if this repository's copy is there)
p5 = pathlib.Path("../usa-utah-forge-geothermal/results/kai_engine_phase5.json")
if p5.exists():
    assert hashlib.sha256(p5.read_bytes()).hexdigest() == F["source"]["sha256"]
    v = json.loads(p5.read_text())["front_correction"]["verdict"]
    for q, x in F["by_rate_kg_s"].items():
        same(f"front correction, {q} kg/s: median |error|", x["median_abs_error"], v["by_rate"][q]["median_abs"], 1e-5)
        assert x["pass"] == v["by_rate"][q]["pass"]
pd.DataFrame(F["by_rate_kg_s"]).T"""

END = r"""print(f"{len(checked)} published numbers recomputed and asserted; every benchmark's pass flag follows from its pre-set rule.")
pd.DataFrame(checked).tail(8)"""

n1 = nb([
("md", """# Reservoir Lab benchmarks: exact answers, scored in public

**KAI-GeoEnergy · KAI Reservoir Lab**

**Question.** Does the KAI Reservoir Lab solver give the right answer where the right answer is known?

The KAI engine (private) ran every benchmark below with `kai-engine reference reslab-benchmarks` and wrote one file,
`results/reslab_benchmarks.json`. **The pass rules were set before running** and are written in the file beside each
result. This notebook does not trust the file: it recomputes each exact answer with its own short code
(`bench_tools.py`, NumPy and SciPy only), checks every published number against the recomputation, and stops if one
disagrees.

All KAI results are **simulated** by the KAI engine. Six benchmarks have exact answers; one compares with another
simulator (open-DARTS); one with upscaling on SPE10; one with a field log (Utah FORGE). The last section shows a test
that **failed** its own rule."""),
("code", SETUP),
("md", "## The scoreboard\n\nEach line is one scored number. A benchmark passes only if all its lines pass."),
("code", SCORE),
("md", """## 1 · Lauwerier (1955): heat into one aquifer

Cold water flows along a 10 m aquifer; heat conducts in from the rock above and below. The exact answer is a closed
form (an error function). Rule: the largest gap in θ at 100 m is at most 0.03, and θ = 0.5 arrives within 3 % of the
exact time."""),
("code", LAU),
("md", """## 2 · Gringarten, Witherspoon and Ohnishi (1975): parallel fractures

Water flows in thin fractures 20 m apart; the granite blocks between them give up their heat by conduction and
then run out of it. The exact answer is in Laplace space and is inverted numerically (Stehfest). The KAI model is the
dual-continuum (fracture + matrix shells) heat model used for the fractured FORGE granite. Rule: largest gap in θ at
101 m and 199 m at most 0.03; heat balance within 1 %."""),
("code", GWO),
("md", """## 3 · Exact anisotropic doublet: why the full tensor matters

The rock's permeability is 10 times higher in one direction, turned 30° from the grid. The exact breakthrough comes
from mapping the plane to an isotropic one. Rule: the full-tensor model's grid-converged breakthrough (Richardson)
within 2 % of exact. The diagonal-only model is shown, not scored: it is what a model without cross terms predicts."""),
("code", ANI),
("md", """## 4 · SPE10: near-well upscaling on channelled layers

A coarse model (5 × 5 fine cells into one) should give the fine model's rate between two wells. Old methods average
permeability and use the Peaceman well index. Rule: global transmissibility + near-well index within 1 %, local
transmissibility + near-well index within 10 %, on layers 36 and 85."""),
("code", SPE),
("md", """## 5 · open-DARTS: the same doublet in another simulator

open-DARTS 2.1.0 (TU Delft's open simulator) runs in its own environment as a separate process. Rule: breakthrough
within 5 %, produced temperature within 0.5 °C every year for 20 years, pressure difference within 2 %."""),
("code", DARTS),
("md", "## 6 · Theis, Thiem and Peaceman: pressure around a pumped well\n\nRule: Theis within 2 % at 50, 100 and 200 m; Thiem within 1 %; Peaceman within 2 %."),
("code", THEIS),
("md", "## 7 · Ramey (1962) and Darcy–Weisbach: the well itself\n\nRule: temperature within 0.1 °C of Ramey; pressure within 0.1 % of hydrostatic plus friction."),
("code", WB),
("md", """## 8 · Gringarten and Sauty (1975): when the cold front arrives, and the grid

An isolated doublet has an exact breakthrough time (the streamline solution). Rule: the TVD scheme's grid-converged
value within 2 % of exact; and on 20 m cells the first-order model's 5 % drop between 0.6 and 1.3 times the
Gringarten–Sauty first arrival. It is early (numerical dispersion), and we say so: published breakthrough times are
grid-converged values with their error."""),
("code", GS),
("md", """## 9 · Utah FORGE: the temperature model against a measured log

Field data: the FORGE 3-D temperature model (GDR 1205) against the 58-32 log of November 2018 (GDR 1101), both CC BY
4.0. Rule: RMSE at most 3 °C."""),
("code", FORGE),
("md", """## Where it still fails

The phase 5 **front correction** tried to let a coarse (70 m) model say when cold water arrives. Its rule, set in
advance: median error within 15 % and P10, P90 within ±30 % at 10 and 40 kg/s, against 12 fine runs. It **failed** at
10 kg/s: it removes most of the scatter but leaves corrected times 10–20 % early. So coarse models publish 30-year heat,
not breakthrough times. This result is not rerun here (each fine run takes minutes); the file carries the verdict
and the SHA-256 of the run file it came from."""),
("code", FAIL),
("md", "## Summary"),
("code", END),
])

if __name__ == "__main__":
    nbf.write(n1, "01_benchmarks.ipynb")
    print("wrote 01_benchmarks.ipynb")
