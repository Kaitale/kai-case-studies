"""Writes 01_forge_well_tests.ipynb (then run: jupyter nbconvert --to notebook --execute --inplace 01_forge_well_tests.ipynb).

MIT, (c) 2026 KAI Water & Energy.
"""
import nbformat as nbf

nb = nbf.v4.new_notebook()
md = lambda s: nb.cells.append(nbf.v4.new_markdown_cell(s))
code = lambda s: nb.cells.append(nbf.v4.new_code_cell(s))

md("""# Utah FORGE well tests through the KAI Well Test Studio

**KAI-GeoEnergy · Well Test Studio · public U.S. Department of Energy data (CC BY 4.0).**

Question: *does the studio read a real minifrac and a real stimulation falloff the way the operators' own reports do?*

- **Well 16B(78)-32 minifracs MF-1 to MF-7** (June–July 2023; data GDR 1570, report GDR 1596): the instantaneous
  shut-in pressure (ISIP) and the closure pressure, which is the estimate of the minimum horizontal stress (Shmin).
- **Well 16A(78)-32 stage 1** (April 2022; data GDR 1379, falloff analysis GDR 1408): the G-function after shut-in.
  The Colorado School of Mines analysis found no fracture closure.

The interpretation was done by the studio's library (`lib/welltest` in the KAI portal) through
`scripts/welltest-forge.mjs`; its output is `results/welltest_forge.json`. This notebook checks that file against the
data and the published reports: every number it states is asserted below. The agreement thresholds (ISIP within 3 %,
closure within 5 %) were set before the data were analysed.""")

code("""import csv, hashlib, json, re
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(".")
R = json.loads((HERE / "results" / "welltest_forge.json").read_text())
PSI = 6894.75729
# the CSVs the studio read are the ones in data/
for name, sha in R["sources"]["csv_sha256"].items():
    got = hashlib.sha256((HERE / "data" / name).read_bytes()).hexdigest()
    assert got == sha, name
print("inputs verified:", len(R["sources"]["csv_sha256"]), "files")
assert R["thresholds"]["isip_rel"] == 0.03 and R["thresholds"]["closure_rel"] == 0.05
assert [g["licence"] for g in R["sources"]["gdr"]] == ["CC BY 4.0"] * 4""")

md("""## 1. The report's numbers, as transcribed

The ISIP and bi-linear closure of every cycle compared come from Tables 3-1 to 3-7 of the GDR 1596 report. They are
checked here against `PUBLISHED.md`, where each row is quoted with its page.""")

code("""pub = (HERE / "PUBLISHED.md").read_text()
rows = {}
for m in re.finditer(r"^\\| MF-(\\d)/(\\d) \\| [^|]+\\| [^|]+\\| [^|]+\\| [^|]+\\| (\\d+) \\([\\d.]+\\) \\| (—|\\d+)", pub, re.M):
    rows[(f"MF{m.group(1)}", int(m.group(2)))] = (int(m.group(3)), None if m.group(4) == "—" else int(m.group(4)))
n = 0
for mf in R["minifracs"]:
    for c in mf["cycles"]:
        isip, bi = rows[(mf["test"], c["cycle"])]
        assert c["report"]["isip_psi"] == isip and c["report"]["closure_bilinear_psi"] == bi, (mf["test"], c["cycle"])
        n += 1
print(n, "report cycles match PUBLISHED.md")
assert n == 17""")

md("""## 2. ISIP and closure: the studio against the report""")

code("""T = R["thresholds"]
table = []
for mf in R["minifracs"]:
    for c in mf["cycles"]:
        s, r = c["studio"], c["report"]
        if s is None:
            table.append((mf["test"], c["cycle"], r["isip_psi"], None, r["closure_bilinear_psi"], None, None, None, c["unmatched"]))
            continue
        e_isip = (s["isip_psi"] - r["isip_psi"]) / r["isip_psi"]
        ref = r["closure_bilinear_psi"] if r["closure_bilinear_psi"] is not None else r["isip_psi"]
        e_cl = None if s["closure_psi"] is None else (s["closure_psi"] - ref) / ref
        assert abs(e_isip - c["misfit"]["isip_rel"]) < 1e-3 * max(1, abs(e_isip))
        assert (e_cl is None) == (c["misfit"]["closure_rel"] is None)
        if e_cl is not None:
            assert abs(e_cl - c["misfit"]["closure_rel"]) <= 1e-3 * abs(e_cl) + 1e-6
        assert c["agrees"]["isip"] == (abs(e_isip) <= T["isip_rel"])
        table.append((mf["test"], c["cycle"], r["isip_psi"], s["isip_psi"], ref, s["closure_psi"], round(100 * e_isip, 2), None if e_cl is None else round(100 * e_cl, 2), s["leakoff"]))
print(f"{'test':5} {'cyc':>3} {'ISIP rep':>8} {'studio':>7} {'closure rep':>11} {'studio':>7} {'ISIP %':>7} {'clos %':>7}  shape")
for t in table:
    print(f"{t[0]:5} {t[1]:>3} {t[2]:>8} {str(t[3]):>7} {str(t[4]):>11} {str(t[5]):>7} {str(t[6]):>7} {str(t[7]):>7}  {t[8]}")""")

code("""S = R["summary"]
compared = [t for t in table if t[3] is not None]
closures = [t for t in compared if t[7] is not None]
assert S["minifrac_cycles_compared"] == len(compared) == 15
assert S["isip_within"] == sum(abs(t[6]) <= 3 for t in compared) == 15
assert S["closure_compared"] == len(closures) == 12
assert S["closure_within"] == sum(abs(t[7]) <= 5 for t in closures) == 10
assert S["unmatched"] == ["MF6/3", "MF7/1"]
worst = sorted(closures, key=lambda t: -abs(t[7]))[:2]
assert [(w[0], w[1]) for w in worst] == [("MF2", 1), ("MF4", 3)]
assert round(worst[0][7], 1) == -6.9 and round(worst[1][7], 1) == -5.7
print("ISIP within 3 %:", S["isip_within"], "of", S["minifrac_cycles_compared"], "· median |misfit|", round(100 * S["isip_median_abs_misfit"], 2), "%")
print("closure within 5 %:", S["closure_within"], "of", S["closure_compared"], "picked · median |misfit|", round(100 * S["closure_median_abs_misfit"], 2), "%")
print("outside 5 %:", [(w[0], w[1], w[7]) for w in worst])
not_picked = [t for t in compared if t[7] is None]
print("no closure picked:", [(t[0], t[1], t[8]) for t in not_picked])
assert [(t[0], t[1]) for t in not_picked] == [("MF4", 1), ("MF5", 1), ("MF5", 2)]""")

md("""An independent check of the studio's ISIP: the first reading after the shut-in, read here straight from the CSV,
must lie within 2 % of it (the ISIP is a short extrapolation back to the moment of shut-in).""")

code("""def load(name):
    with open(HERE / "data" / name) as f:
        r = [x for x in csv.DictReader(f) if x["pressure_MPa"] != ""]  # gaps in the gauge record
    return [float(x["time_s"]) for x in r], [float(x["pressure_MPa"]) * 1e6 / PSI for x in r]
worst_first = 0
for mf in R["minifracs"]:
    t, p = load(f"16B_{mf['test']}_downhole.csv")
    for c in mf["cycles"]:
        s = c["studio"]
        if s is None:
            continue
        k = next(i for i, x in enumerate(t) if x > s["shut_at_s"])
        worst_first = max(worst_first, abs(p[k] - s["isip_psi"]) / s["isip_psi"])
assert worst_first < 0.02
print("largest gap between the first shut-in reading and the studio ISIP:", round(100 * worst_first, 2), "%")""")

md("""## 3. 16A(78)-32 stage 1: no closure

Surface pressure (the service company's record, then the rig's wellhead gauge for the four-hour shut-in). The
studio's G-function finds no straight stretch and no closure, as the Colorado School of Mines analysis did.""")

code("""s1 = R["stage1"]
t, p = load("16A_stage1_surface.csv")
ts = s1["shut_in_s"]
def at(minutes):
    return round(next(pp for tt, pp in zip(t, p) if tt >= ts + 60 * minutes))
for m, key, published in [(5, "p5_psi", 3715), (10, "p10_psi", 3582), (15, "p15_psi", 3501)]:
    assert abs(at(m) - s1["studio"][key]) <= 1, (m, at(m), s1["studio"][key])  # the JSON keeps 4 significant figures
    assert s1["published"][key] == published
    assert abs(at(m) - published) / published < 0.005
assert s1["studio"]["closure"] is None and s1["agrees_no_closure"] is True
assert s1["published"]["isip_surface_psi"] == 4019 and round(s1["studio"]["isip_surface_psi"]) == 3994
assert round(100 * s1["misfit"]["isip_rel"], 1) == -0.6
print("shut-in pressures 5/10/15 min (studio, published):", [(at(m), v) for m, v in [(5, 3715), (10, 3582), (15, 3501)]])
print("surface ISIP studio", round(s1["studio"]["isip_surface_psi"]), "psi against 4,019 psi published (", round(100 * s1["misfit"]["isip_rel"], 1), "%); closure:", s1["studio"]["closure"], "— agrees with GDR 1408")""")

md("""## 4. Figures""")

code("""fig, axes = plt.subplots(2, 4, figsize=(14, 6.5))
for ax, mf in zip(axes.flat, R["minifracs"]):
    for c in mf["cycles"]:
        s = c["studio"]
        if s is None:
            continue
        line, = ax.plot(s["curve"]["G"], s["curve"]["GdPdG_psi"], lw=1, label=f"cycle {c['cycle']}")
        if s["closure_G"] is not None:
            k = min(range(len(s["curve"]["G"])), key=lambda i: abs(s["curve"]["G"][i] - s["closure_G"]))
            ax.plot(s["curve"]["G"][k], s["curve"]["GdPdG_psi"][k], "o", color=line.get_color())
    ax.set_title(mf["test"], fontsize=10); ax.set_xlabel("G"); ax.set_ylabel("G·dP/dG (psi)")
    ax.legend(fontsize=7)
ax = axes.flat[7]
c = s1["studio"]["curve"]
ax.plot(c["G"], c["GdPdG_psi"], color="k", lw=1)
ax.set_title("16A stage 1 (surface): no closure", fontsize=10); ax.set_xlabel("G")
fig.tight_layout()
(HERE / "figures").mkdir(exist_ok=True)
fig.savefig(HERE / "figures" / "forge_gfunction.png", dpi=130)

fig, ax = plt.subplots(figsize=(8, 3.4))
lab = [f"{t[0]}/{t[1]}" for t in compared]
ax.bar(range(len(compared)), [t[6] for t in compared], width=0.4, label="ISIP misfit %")
ax.bar([i + 0.4 for i in range(len(compared))], [t[7] if t[7] is not None else 0 for t in compared], width=0.4, label="closure misfit % (0 = not picked)")
for y in (-5, 5): ax.axhline(y, color="r", lw=0.6, ls="--")
for y in (-3, 3): ax.axhline(y, color="grey", lw=0.6, ls=":")
ax.set_xticks(range(len(compared)), lab, rotation=60, fontsize=7); ax.set_ylabel("studio − report (%)"); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(HERE / "figures" / "forge_misfit.png", dpi=130)
print("figures written")""")

md("""## 5. What this does and does not show

- The studio's ISIP agrees with the report's in all 15 cycles it could match (within 3 %); its G-function closure
  agrees within 5 % in 10 of the 12 cycles where it picked one. In MF-2 cycle 1 and MF-4 cycle 3 it calls the
  leak-off pressure-dependent and picks closure 6–7 % lower than the report's bi-linear method; in three cycles it
  finds no closure the record can show. Two report cycles (MF-6/3, MF-7/1) could not be matched in the labelled record.
- In most of these cycles the report's own closure lies within about 1 % of its ISIP (small net pressures), so the
  closure comparison adds less than it seems; MF-2/1, MF-3/2 and MF-4/2–3 are the cycles where the two differ.
- The report's best Shmin (0.6 psi/ft, from the MF-2 ISIP) and its cooling adjustment are the authors' judgement;
  the studio gives the picks, not that judgement.
- 16A stage 1: the studio agrees there is no closure. It reads the surface record only; the CSM permeability
  (0.492 mD from linear flow on a bottom-hole pressure) is not reproduced, because the bottom-hole conversion is not
  stated in the source.
- No partnership with Utah FORGE or the U.S. Department of Energy is implied; the data are public.""")

nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, "01_forge_well_tests.ipynb")
