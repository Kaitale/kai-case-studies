"""Writes 01_uhs_benchmark.ipynb (run: python make_notebook.py; then execute it with nbconvert)."""
import nbformat as nbf

nb = nbf.v4.new_notebook()
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
nb.cells = [
md("""# Underground hydrogen storage: the Hogeweg et al. (2022) benchmark, checked in the open

Hogeweg, Strobel and Hagemann (2022) set a benchmark for hydrogen storage simulators: a sandstone gas field, one well,
natural gas converted to storage by four pressure-controlled injections, then four storage cycles. Case I blends 10 %
hydrogen into the injected gas, Case II 80 %. ECLIPSE and DuMux took part; their hydrogen recovery is the paper's
Table 5.

KAI ran the benchmark's own decks (TU Clausthal, UHS Benchmark Study v1.0, CC BY) in open-DARTS 2.1.0. The pass rule
was written on 28 Nov 2026, **before any run** (kai-engine `kai_engine/geoenergy/h2/benchmark.py`): for both cases,
KAI's recovery including the cushion phase and for the regular cycles only must each lie between the lower and the
higher of ECLIPSE and DuMux, widened by 1.5 percentage points.

This notebook:
1. downloads the benchmark zip from TU Clausthal (it is not copied here), checks its SHA-256 and works Table 5 out
   again from the participants' own result files;
2. works KAI's recoveries out again from KAI's hydrogen rate curves;
3. applies the rule.

KAI's numbers are simulated by the KAI engine's runner (open-DARTS, run as a separate program); this notebook only
checks them."""),
code("""import hashlib, io, json, urllib.request, zipfile
import numpy as np, matplotlib.pyplot as plt
R = json.load(open("results/uhs_benchmark.json"))
print(R["rule"]); print("rule set:", R["rule_set"])"""),
md("## 1. Table 5 from the participants' own files"),
code("""URL = "https://www.ite.tu-clausthal.de/fileadmin/Sites/ITE/Images/Research/Energy_and_Gas_Storage/TUC_UHS_Benchmark_v1.zip"
raw = urllib.request.urlopen(URL, timeout=120).read()
assert hashlib.sha256(raw).hexdigest() == R["data"]["sha256"]
z = zipfile.ZipFile(io.BytesIO(raw))
assert "License: CC BY" in z.read("TUC_UHS_Benchmark/ReadMe.txt").decode("utf-8-sig")

def participant(name, sign, forward):
    d = np.genfromtxt(io.BytesIO(z.read(name)), delimiter=";", skip_header=1)
    t, q = d[:, 0] / 86400, d[:, 3] * sign                     # days, H2 mol/s (+ in)
    dt = np.diff(np.concatenate([t, [t[-1]]])) if forward else np.diff(np.concatenate([[0], t]))
    inj, prod = np.where(q > 0, q, 0) * dt, np.where(q < 0, -q, 0) * dt
    reg = t > 365 + 1e-9
    return t, q, {"incl_cushion": 100 * prod.sum() / inj.sum(), "regular": 100 * prod[reg].sum() / inj[reg].sum()}

P = {}
for case, n in (("case_I", "I"), ("case_II", "II")):
    P[case] = {"ECLIPSE": participant(f"TUC_UHS_Benchmark/Results/Eclipse/eclipse_case{n}.csv", -1, False),
               "DuMux": participant(f"TUC_UHS_Benchmark/Results/DuMuX/dumux_case{n}.csv", 1, True)}
for row in R["score"]["rows"]:
    for sim, col in (("ECLIPSE", "eclipse_pct"), ("DuMux", "dumux_pct")):
        got = P[row["case"]][sim][2][row["metric"]]
        assert abs(got - row[col]) < 0.006, (row, sim, got)
        print(f'{row["case"]:8s} {row["metric"]:13s} {sim:8s} Table 5 {row[col]:6.2f} %  from its file {got:6.2f} %')"""),
md("""ECLIPSE reports each rate over the step that ends at its time, DuMux over the step that starts at it; summed that way
the files give Table 5 exactly. So *recovery including the cushion phase* is all hydrogen produced over all hydrogen
injected from 1 January 2018, and *regular cycles only* is the same from 1 January 2019."""),
md("## 2. KAI's recoveries from KAI's rate curves"),
code("""K = {}
for case, c in R["curves"].items():
    t, q = np.array(c["t_days"]), np.array(c["h2_rate_kmol_d"])
    dt = np.diff(np.concatenate([[0], t]))
    inj, prod = np.where(q > 0, q, 0) * dt, np.where(q < 0, -q, 0) * dt
    reg = t > 365 + 1e-9
    K[case] = {"incl_cushion": 100 * prod.sum() / inj.sum(), "regular": 100 * prod[reg].sum() / inj[reg].sum()}
    assert abs(t[-1] - 1505) < 1e-6
ok = True
for row in R["score"]["rows"]:
    v = K[row["case"]][row["metric"]]
    assert abs(round(v, 2) - row["kai_pct"]) < 1e-9
    lo, hi = min(row["eclipse_pct"], row["dumux_pct"]) - 1.5, max(row["eclipse_pct"], row["dumux_pct"]) + 1.5
    inside = lo <= round(v, 2) <= hi
    assert inside == row["inside"]
    ok &= inside
    print(f'{row["case"]:8s} {row["metric"]:13s} KAI {v:6.2f} %   band {lo:.2f}–{hi:.2f} %   {"inside" if inside else "OUTSIDE"}')
assert ok == R["score"]["passed"]
print("PASS" if ok else "FAIL")"""),
code("""fig, ax = plt.subplots(2, 1, figsize=(11, 6.5), sharex=True)
for a, case in zip(ax, ("case_I", "case_II")):
    for sim, st in (("ECLIPSE", "--"), ("DuMux", ":")):
        t, q, _ = P[case][sim]
        a.plot(t, q * 86.4, st, lw=1, label=sim)                # mol/s -> kmol/day
    c = R["curves"][case]
    a.plot(c["t_days"], c["h2_rate_kmol_d"], "k", lw=1, label="KAI (open-DARTS)")
    a.set_ylabel("H₂ rate, kmol/day (+ in)"); a.set_title(case.replace("case_", "Case ")); a.axhline(0, color="0.7", lw=.5)
ax[0].legend(fontsize=8); ax[1].set_xlabel("days from 1 Jan 2018"); fig.tight_layout()
fig.savefig("figures/h2_rates.png", dpi=120)"""),
md("""## What KAI did differently from the decks

These are stated in the engine's result and repeated here; the rule was applied to the run as it is."""),
code("""for d in R["deviations"]:
    print("•", d)"""),
md("""Sources: Hogeweg, S., Strobel, G. and Hagemann, B. (2022), *Computational Geosciences* 26, 1367–1378,
doi:10.1007/s10596-022-10163-5 (CC BY 4.0). Data: Clausthal University of Technology, Institute of Subsurface Energy
Systems, UHS Benchmark Study v1.0 (CC BY), used under CC BY 4.0 as every file in it states; the GRO.data record of the
same data says CC BY-NC-SA 4.0, and KAI will correct course if the authors say otherwise."""),
]
nbf.write(nb, "01_uhs_benchmark.ipynb")
