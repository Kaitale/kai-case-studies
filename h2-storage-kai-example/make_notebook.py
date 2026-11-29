"""Build and run 01_h2_storage.ipynb from results/h2_storage_case.json (MIT, © 2026 KAI Water & Energy).

    python make_notebook.py        # writes the notebook, runs it, saves the figure

The JSON is the KAI engine's output for the worked example (`kai-engine uhs case`); the engine is not open source. The
notebook reads it, checks it, draws it, and asserts every number that the README and the website quote.
"""

from __future__ import annotations

import json
from pathlib import Path

import nbformat
from nbclient import NotebookClient

HERE = Path(__file__).parent
NB = HERE / "01_h2_storage.ipynb"


def published() -> dict:
    """The numbers the README and kai-geoenergy.html quote, taken from the result file (rounded as quoted)."""
    d = json.loads((HERE / "results" / "h2_storage_case.json").read_text())
    c = d["cycles"]
    last, first = c[-1], c[0]
    return {
        "members": d["members"],
        "cycles": len(c),
        "recovery_first_p50_pct": round(100 * first["recovery"]["p50"]),
        "recovery_last_p50_pct": round(100 * last["recovery"]["p50"]),
        "recovery_last_p10_pct": round(100 * last["recovery"]["p10"]),
        "recovery_last_p90_pct": round(100 * last["recovery"]["p90"]),
        "purity_first_p50_pct": round(100 * first["purity_mean"]["p50"], 1),
        "purity_last_p50_pct": round(100 * last["purity_mean"]["p50"], 1),
        "working_gas_last_p50_gwh": round(last["h2_out_gwh"]["p50"]),
        "benchmark_status": d["benchmark"]["status"],
    }


CELLS = [
    ("md", """# Underground hydrogen storage: a worked example (synthetic store)

**KAI-GeoEnergy · screening, not bankable engineering · hydrogen storage is a Preview (its published benchmark passed, 29 Nov 2026).**

The question a client pays for: *how much hydrogen can we cycle through this site, how much cushion gas, what recovery
and purity per cycle, and what are the losses, with P10–P90?*

The store here is **made up by KAI** to show the method; it is not a real place. The numbers come from one run of the
KAI engine's screening model (a radial vertical-equilibrium gas-water model with real-gas tables, mixing of hydrogen
and cushion gas, water coning and screening losses), stored in `results/h2_storage_case.json`. The engine is not open
source; this notebook reads its output, checks it and asserts every number the README and the website quote.

The published benchmark (Hogeweg, Strobel and Hagemann 2022) **passed** on 29 Nov 2026 with KAI's open-DARTS runner on
the benchmark's own decks (see the last section and [h2-storage-benchmark-hogeweg](../h2-storage-benchmark-hogeweg/)).
That run proves the engine's compositional runner; the screening model used here is simpler."""),
    ("code", """import json
from pathlib import Path
import matplotlib.pyplot as plt

d = json.loads(Path("results/h2_storage_case.json").read_text())
assert d["schema"] == "kai.uhs.result/1" and d["label"] == "Screening, not bankable engineering"
assert d["case"]["synthetic"] is True
inp = d["inputs"]
print("store:", inp["site"], "\\nrock:", inp["rock"], "\\ncushion:", inp["cushion"], "\\ncycles:", inp["cycles"], "\\nwells:", inp["wells"])
print("members:", d["members"])"""),
    ("md", "## Every P10 ≤ P50 ≤ P90, every share between 0 and 1"),
    ("code", """for c in d["cycles"]:
    for k, v in c.items():
        if isinstance(v, dict):
            assert v["p10"] <= v["p50"] + 1e-12 <= v["p90"] + 2e-12, (c["cycle"], k)
    for k in ("recovery", "purity_mean", "purity_end"):
        assert 0 <= c[k]["p10"] and c[k]["p90"] <= 1, (c["cycle"], k)
print("checked", len(d["cycles"]), "cycles")"""),
    ("md", "## Per cycle: recovery, purity, working gas and what stays behind"),
    ("code", """rows = []
for c in d["cycles"]:
    rows.append((c["cycle"], c["recovery"]["p50"], c["recovery"]["p10"], c["recovery"]["p90"], c["purity_mean"]["p50"],
                 c["h2_out_gwh"]["p50"], c["trapped_h2_msm3"]["p50"], c["dissolved_h2_msm3"]["p50"], c["water_m3"]["p50"]))
print(f"{'cycle':>5} {'recovery P50 (P10-P90)':>24} {'purity':>7} {'GWh':>6} {'trapped':>8} {'dissolved':>9} {'water m3':>9}")
for r in rows:
    print(f"{r[0]:>5} {100*r[1]:>10.0f} % ({100*r[2]:.0f}-{100*r[3]:.0f} %) {100*r[4]:>6.1f}% {r[5]:>6.0f} {r[6]:>8.1f} {r[7]:>9.2f} {r[8]:>9.0f}")"""),
    ("code", """fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
cy = [c["cycle"] for c in d["cycles"]]
for a, key, title in ((ax[0], "recovery", "H2 recovered in the cycle"), (ax[1], "purity_mean", "H2 share of the gas withdrawn")):
    p50 = [100 * c[key]["p50"] for c in d["cycles"]]
    lo = [100 * c[key]["p10"] for c in d["cycles"]]
    hi = [100 * c[key]["p90"] for c in d["cycles"]]
    a.fill_between(cy, lo, hi, alpha=0.3, color="#c9a227", label="P10–P90")
    a.plot(cy, p50, "o-", color="#8a6d12", label="P50")
    a.set_xlabel("cycle"); a.set_ylabel("%"); a.set_title(title); a.set_xticks(cy); a.legend()
fig.suptitle("Synthetic store, screening model (simulated)")
fig.tight_layout()
Path("figures").mkdir(exist_ok=True)
fig.savefig("figures/h2_recovery_purity.png", dpi=150)"""),
    ("md", "## Cushion gas: N₂, CH₄ or CO₂ (base case, one member each)"),
    ("code", """for r in d["cushion_comparison"]["runs"]:
    l = r["cycles"][-1]
    print(f"{r['cushion']:>4}: last-cycle recovery {100*l['recovery']:.0f} %, purity {100*l['purity_mean']:.1f} %, working gas {l['h2_out_gwh']:.0f} GWh")"""),
    ("md", "## What the run flags"),
    ("code", """for f in d["flags"]:
    print(f"[{f['level']}] {f['text']}")"""),
    ("md", """## The published benchmark: passed

Hogeweg, S., Strobel, G. and Hagemann, B. (2022), *Benchmark study for the simulation of Underground Hydrogen Storage
operations*, Computational Geosciences 26, 1367–1378, https://doi.org/10.1007/s10596-022-10163-5 (CC BY 4.0). The pass
rule was set before any run (28 Nov 2026); the targets are the article's Table 5. On 29 Nov 2026 KAI ran the benchmark's
own decks (TU Clausthal, UHS Benchmark Study v1.0, CC BY; used under CC BY 4.0 by the owner's decision, given that the
GRO.data record says CC BY-NC-SA 4.0) with its open-DARTS runner. All four recoveries fell inside their bands, so
hydrogen storage moved from **In build** to **Preview**. The check of that run is in
[h2-storage-benchmark-hogeweg](../h2-storage-benchmark-hogeweg/)."""),
    ("code", """b = d["benchmark"]
print(b["rule"])
for case, t in b["targets"].items():
    print(case, "ECLIPSE", t["ECLIPSE"], "DuMux", t["DuMux"])
print("status:", b["status"], "-", b["why"])
for r in b["rows"]:
    print(f'{r["case"]} {r["metric"]}: KAI {r["kai_pct"]} %, band {r["band_pct"]}, {"inside" if r["inside"] else "outside"}')
    lo, hi = r["band_pct"]; assert (lo <= r["kai_pct"] <= hi) == r["inside"]
assert b["status"] == "passed" and b["passed"] is True and all(r["inside"] for r in b["rows"])"""),
    ("md", "## Every number quoted in the README and on the website"),
    ("code", "PUBLISHED = __PUBLISHED__\n" + """c = d["cycles"]
got = {
    "members": d["members"], "cycles": len(c),
    "recovery_first_p50_pct": round(100 * c[0]["recovery"]["p50"]),
    "recovery_last_p50_pct": round(100 * c[-1]["recovery"]["p50"]),
    "recovery_last_p10_pct": round(100 * c[-1]["recovery"]["p10"]),
    "recovery_last_p90_pct": round(100 * c[-1]["recovery"]["p90"]),
    "purity_first_p50_pct": round(100 * c[0]["purity_mean"]["p50"], 1),
    "purity_last_p50_pct": round(100 * c[-1]["purity_mean"]["p50"], 1),
    "working_gas_last_p50_gwh": round(c[-1]["h2_out_gwh"]["p50"]),
    "benchmark_status": d["benchmark"]["status"],
}
assert got == PUBLISHED, (got, PUBLISHED)
print("all", len(PUBLISHED), "published numbers reproduced")"""),
]


def write_readme(pub: dict) -> None:
    d = json.loads((HERE / "results" / "h2_storage_case.json").read_text())
    i = d["inputs"]
    s, c, k, w = i["site"], i["cushion"], i["cycles"], i["wells"]
    comp = "; ".join(f"{r['cushion']} {100 * r['cycles'][-1]['recovery']:.0f} %" for r in d["cushion_comparison"]["runs"])
    (HERE / "README.md").write_text(f"""# Underground hydrogen storage: a worked example (synthetic store)

**KAI-GeoEnergy · screening, not bankable engineering · hydrogen storage is a Preview (its published benchmark passed, 29 Nov 2026).**

*How much hydrogen can we cycle through this site, how much cushion gas, what recovery and purity per cycle, and what
are the losses, with P10–P90?* This case answers it for a **synthetic domed sandstone store made up by KAI** (not a real
place): crest {s['top_depth_m']:,.0f} m, {s['thickness_m']:.0f} m thick, {s['closure_m']:.0f} m of closure over
{s['closure_radius_m'] / 1000:.1f} km, {i['rock']['k_md']:.0f} mD, {w['n']} wells, {c['volume_msm3']:,.0f} million Sm³ of
{c['gas']} cushion gas, {k['n']} cycles of {k['inject_days']} days of injection and {k['withdraw_days']} days of withdrawal.

| Notebook | Key result |
|---|---|
| [1 · Hydrogen storage, worked example](01_h2_storage.ipynb) | Over {pub['members']} members the store gives back **{pub['recovery_first_p50_pct']} %** of the hydrogen injected in the first cycle and **{pub['recovery_last_p50_pct']} %** (P10–P90 {pub['recovery_last_p10_pct']}–{pub['recovery_last_p90_pct']} %) in cycle {pub['cycles']}; the gas withdrawn is **{pub['purity_first_p50_pct']} %** then **{pub['purity_last_p50_pct']} %** hydrogen; about **{pub['working_gas_last_p50_gwh']} GWh** of hydrogen comes back in the last cycle. Base case by cushion gas, last-cycle recovery: {comp}. *Simulated, screening* |

![Recovery and purity per cycle, P10–P90](figures/h2_recovery_purity.png)

## The model

The KAI engine's screening model (not open source): one well's share of a domed store on a radial grid, gas above
water in vertical equilibrium, Darcy flow of both under the caprock, real-gas properties from the reference equations
of state (H₂ Leachman et al. 2009; mixtures Beckmüller et al. 2021, via CoolProp, MIT), mixing of hydrogen and cushion
gas by dispersion, water coning at the well, and screening losses: residual trapping, dissolution (from the solubility
quoted by Hogeweg et al. 2022) and an optional microbial loss rate. Members vary permeability, kv/kh, porosity, residual
gas saturation and dispersivity. P10 is the low value.

What it does not do: natural-gas fields with many components, lateral heterogeneity, fingering below the grid scale,
heat, geochemistry, coupled fault slip. It is a screening tool, not bankable engineering.

## The published benchmark: passed (benchmark status: {pub['benchmark_status']})

Hogeweg, S., Strobel, G. and Hagemann, B. (2022). Benchmark study for the simulation of Underground Hydrogen Storage
operations. *Computational Geosciences* 26, 1367–1378. https://doi.org/10.1007/s10596-022-10163-5 (CC BY 4.0).

KAI set its pass rule before any run (28 Nov 2026). On 29 Nov 2026 it ran the benchmark's own decks (TU Clausthal, UHS
Benchmark Study v1.0, CC BY; used under CC BY 4.0 by the owner's decision, given that the GRO.data record says
CC BY-NC-SA 4.0; KAI will correct course if the authors say otherwise) with its open-DARTS runner, and all four
hydrogen recoveries fell inside their bands. Hydrogen storage is now a **Preview**. The check is in
[h2-storage-benchmark-hogeweg](../h2-storage-benchmark-hogeweg/). The run proves the engine's compositional runner;
this example uses the simpler screening model.

## Files

* `results/h2_storage_case.json`: the engine's output for this example (CC BY 4.0, © 2026 KAI Water & Energy;
  simulated). `results/published_numbers.json`: the numbers this README and the website quote.
* `make_notebook.py`: writes and runs the notebook (MIT). See [DATA.md](DATA.md) and [LICENCE.md](LICENCE.md).

[KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html#hydrogen-storage) · [Reservoir Lab](https://www.kaiwaterenergy.com/reservoir-lab.html)
""")


def write_data_md() -> None:
    import hashlib
    h = lambda f: hashlib.sha256((HERE / "results" / f).read_bytes()).hexdigest()
    (HERE / "DATA.md").write_text(f"""# Data

| File | What | SHA-256 |
|---|---|---|
| `results/h2_storage_case.json` | KAI engine output, `kai-engine uhs case` (schema kai.uhs.result/1), synthetic store | `{h('h2_storage_case.json')}` |
| `results/published_numbers.json` | the numbers the README and the website quote, from the file above | `{h('published_numbers.json')}` |

No external data files: the store is made up by KAI. See [LICENCE.md](LICENCE.md).
""")


def main() -> None:
    pub = published()
    nb = nbformat.v4.new_notebook()
    for kind, src in CELLS:
        src = src.replace("__PUBLISHED__", json.dumps(pub, indent=1))
        nb.cells.append(nbformat.v4.new_markdown_cell(src) if kind == "md" else nbformat.v4.new_code_cell(src))
    nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
    NotebookClient(nb, timeout=300, kernel_name="python3", resources={"metadata": {"path": str(HERE)}}).execute()
    nbformat.write(nb, NB)
    (HERE / "results" / "published_numbers.json").write_text(json.dumps(pub, indent=1) + "\n")
    write_readme(pub)
    write_data_md()
    print(f"wrote {NB}", pub)


if __name__ == "__main__":
    main()
