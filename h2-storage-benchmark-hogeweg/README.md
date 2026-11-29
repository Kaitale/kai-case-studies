# Underground hydrogen storage: the Hogeweg et al. (2022) benchmark

**KAI-GeoEnergy · hydrogen storage · Preview (since 29 Nov 2026).** Screening, not bankable engineering.

Hogeweg, Strobel and Hagemann (2022) set a benchmark for hydrogen storage simulators on a semi-artificial sandstone gas
field with one well: natural gas is converted to storage by four pressure-controlled injections in 2018, then four
regular cycles follow (90 days injection at 6 × 10⁵ Sm³/day, 90 days idle, 90 days production, 15 days idle). Case I
blends 10 % hydrogen into the injected gas, Case II 80 %. ECLIPSE and DuMux took part.

KAI ran the benchmark's own decks (the 61 × 61 × 12 corner-point grid, eight components, the full schedule) in
open-DARTS 2.1.0, run by the KAI engine as a separate program. The pass rule was written on 28 Nov 2026, before any run:
both cases, both recoveries, each between the lower and the higher of ECLIPSE and DuMux, widened by 1.5 percentage points.

| Case | Hydrogen recovery | ECLIPSE / DuMux (%) | Band (%) | KAI (%) |
|---|---|---|---|---|
| I (10 % H₂) | including the cushion phase | 39.22 / 39.23 | 37.72–40.73 | 38.20 |
| I (10 % H₂) | regular cycles only | 98.37 / 98.83 | 96.87–100.33 | 98.05 |
| II (80 % H₂) | including the cushion phase | 38.08 / 38.75 | 36.58–40.25 | 37.33 |
| II (80 % H₂) | regular cycles only | 98.31 / 98.76 | 96.81–100.26 | 97.93 |

**All four inside: passed.** KAI is below both participants in all four numbers (by 0.4 to 1.4 points) and inside
only because the rule widens the band by 1.5 points. What KAI did differently from the decks is listed in
`results/uhs_benchmark.json` (`deviations`) and printed by the notebook. The pass proves the engine's compositional
runner on this benchmark; the screening model in KAI's Reservoir Lab is simpler and says so.

The notebook downloads the benchmark zip from TU Clausthal at run time, checks its SHA-256, works Table 5 out again from
the participants' own result files, works KAI's numbers out again from KAI's hydrogen rate curves and applies the rule.

![Hydrogen rates](figures/h2_rates.png)

## Files

* `01_uhs_benchmark.ipynb`, written and run by `make_notebook.py` (MIT).
* `results/uhs_benchmark.json`: the KAI engine's output, `kai-engine uhs benchmark` (simulated; CC BY 4.0, © 2026 KAI Water & Energy).
* See [DATA.md](DATA.md) and [LICENCE.md](LICENCE.md).

[KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html#hydrogen-storage) · [Worked example](../h2-storage-kai-example/)
