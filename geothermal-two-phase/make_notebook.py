"""Build and run 01_two_phase.ipynb from results/ (MIT, © 2026 KAI Water & Energy).

    python make_notebook.py        # writes the notebook, runs it, saves the figures

The JSON files are the KAI engine's output: `kai-engine reference tp-synthetic` (a synthetic rift-type field made up by
KAI from textbook ranges; no field's data) and the two-phase group of `kai-engine reference reslab-benchmarks`. The
engine is not open source. The notebook reads them, checks them, draws them and asserts every number the README and
the website quote.
"""

from __future__ import annotations

import json
from pathlib import Path

import nbformat
from nbclient import NotebookClient

HERE = Path(__file__).parent
NB = HERE / "01_two_phase.ipynb"

CELLS = [
    ("md", """# High-temperature (two-phase) geothermal: benchmarks and a synthetic field

**KAI-GeoEnergy · two-phase is In build · screening, not bankable engineering.**

The question a client pays for: *how many MWe can this high-temperature field support for 25–30 years, how fast do
pressure and enthalpy fall, where does the boiling zone grow, and where should we reinject, with P10–P90?*

Two parts: (1) the two-phase benchmarks, each scored against a rule written before the first run (the 1980
Stanford/US DOE Geothermal Model Intercomparison Study problems, open-DARTS against Waiwera, the steam table and the
flash sums); (2) a **synthetic** rift-type field made up by KAI from textbook ranges. Fields of this kind exist in the
East African Rift; **no real field's data is used**."""),
    ("code", """import json
from pathlib import Path
import matplotlib.pyplot as plt

B = json.loads(Path("results/tp_benchmarks.json").read_text())
S = json.loads(Path("results/tp_synthetic.json").read_text())
assert B["schema"] == "kai.benchmarks/1"
assert S["synthetic"] is True
for w in ("KenGen", "GDC", "MEMD", "PAU", "Olkaria", "Menengai"):
    assert w not in json.dumps(S), w          # no field's data, no field's name
checked = []
def same(what, a, b, tol=1e-9):
    assert abs(a - b) <= tol, (what, a, b)
    checked.append(what)"""),
    ("md", "## 1 · The benchmarks\n\nEvery metric must agree with its own rule (the pass flags follow from the numbers)."),
    ("code", """rows = []
for b in B["benchmarks"]:
    assert b["group"] == "two_phase"
    stopped = b.get("darts_status") not in (None, "ok")   # open-DARTS stopped before the end: counted as failed
    for m in b["metrics"]:
        assert (abs(m["value"]) <= m["limit"] and not stopped) == m["pass"], (b["id"], m["label"])
        rows.append((b["id"], m["label"], m["value"], m["limit"], m["pass"]))
    assert b["pass"] == (bool(b["metrics"]) and all(m["pass"] for m in b["metrics"])), b["id"]
passed = [b["id"] for b in B["benchmarks"] if b["pass"]]
failed = [b["id"] for b in B["benchmarks"] if not b["pass"]]
print("pass:", passed); print("fail:", failed)
# a corrected rule (29 Nov 2026) stands right after the rule it corrects, which stays in the file
for i, b in enumerate(B["benchmarks"]):
    if b.get("corrects"):
        assert B["benchmarks"][i - 1]["id"] == b["corrects"] or B["benchmarks"][i - 1].get("corrects") == b["corrects"], b["id"]
for r in rows: print(f"{r[0]:12s} {r[1][:58]:58s} {r[2]:10.4g} rule {r[3]:g} {'pass' if r[4] else 'FAIL'}")
same("benchmarks passed", len(passed), PUBLISHED["benchmarks_passed"], 0)
same("benchmarks in the group", len(B["benchmarks"]), PUBLISHED["benchmarks"], 0)
# two-phase moves from "not modelled" to modelled only when every one passes
assert PUBLISHED["two_phase_modelled"] == (not failed)"""),
    ("md", "## 2 · The synthetic field\n\nEvery input sits inside the textbook range it is quoted with."),
    ("code", """for k, v in S["ranges"].items():
    assert v["low"] <= v["value"] <= v["high"], k
    print(f"{k}: {v['value']:g} {v['unit']} (range {v['low']:g}–{v['high']:g}, {S['sources'][v['source']]})")
    checked.append("range: " + k)
r = S["result"]
print(r.get("label")); [print(" -", a) for a in r.get("assumptions", [])]"""),
    ("code", """if r.get("members_ok"):
    t = r["t_years"]
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].fill_between(t, r["mwe"]["p10"], r["mwe"]["p90"], color="#c9a227", alpha=.25, label="P10–P90")
    ax[0].plot(t, r["mwe"]["p50"], color="#c9a227", lw=2, label="P50"); ax[0].set(xlabel="years", ylabel="gross MWe (single flash)")
    for n, w in r["wells"].items():
        if w["kind"] == "producer": ax[1].plot(t, w["h_kjkg"]["p50"], label=n)
    ax[1].set(xlabel="years", ylabel="flowing enthalpy, kJ/kg (P50)"); ax[0].legend(frameon=False); ax[1].legend(frameon=False)
    Path("figures").mkdir(exist_ok=True); fig.savefig("figures/tp_synthetic.png", dpi=110, bbox_inches="tight")
    h = r["headline"]
    same("MWe at the start, P50", round(h["mwe_start"]["p50"], 1), PUBLISHED["mwe_start_p50"], 1e-9)
    same("MWe at the end, P50", round(h["mwe_end"]["p50"], 1), PUBLISHED["mwe_end_p50"], 1e-9)
    same("members", r["members_ok"], PUBLISHED["members"], 0)
    for b in ("mwe", "steam_kgs"):
        assert all(a <= c <= e for a, c, e in zip(r[b]["p10"], r[b]["p50"], r[b]["p90"]) if None not in (a, c, e)), b
else:
    print("The engine run did not finish:", r.get("note"))
    assert PUBLISHED["members"] == 0
print(len(checked), "numbers checked")"""),
]


def published() -> dict:
    b = json.loads((HERE / "results" / "tp_benchmarks.json").read_text())
    s = json.loads((HERE / "results" / "tp_synthetic.json").read_text())
    r = s["result"]
    h = r.get("headline") or {}
    out = {"benchmarks": len(b["benchmarks"]), "benchmarks_passed": sum(x["pass"] for x in b["benchmarks"]),
           "two_phase_modelled": all(x["pass"] for x in b["benchmarks"]), "members": r.get("members_ok") or 0}
    if h:
        out["mwe_start_p50"] = round(h["mwe_start"]["p50"], 1)
        out["mwe_end_p50"] = round(h["mwe_end"]["p50"], 1)
    return out


def main() -> None:
    pub = published()
    (HERE / "results" / "published_numbers.json").write_text(json.dumps(pub, indent=1) + "\n")
    nb = nbformat.v4.new_notebook()
    cells = []
    for kind, src in CELLS:
        if kind == "code" and src.startswith("import json"):
            src = src + "\nPUBLISHED = json.loads(Path('results/published_numbers.json').read_text())"
        cells.append(nbformat.v4.new_markdown_cell(src) if kind == "md" else nbformat.v4.new_code_cell(src))
    nb.cells = cells
    NotebookClient(nb, timeout=300, kernel_name="python3", resources={"metadata": {"path": str(HERE)}}).execute()
    nbformat.write(nb, NB)
    print("wrote", NB, pub)


if __name__ == "__main__":
    main()
