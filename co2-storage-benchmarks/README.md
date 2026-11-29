# CO₂ storage: KAI's benchmarks, checked in the open

**Status: in build.** KAI-GeoEnergy's CO₂ storage tools (a capacity screener and a two-phase CO₂–brine injection run)
are scored here against published answers before they are offered as more than a preview. The pass rules were set
before the runs (kai-engine `docs/co2/BENCHMARK_RULES.md`, 28 Nov 2026).

| Check | Rule | Result |
|---|---|---|
| CO₂ density and viscosity vs NIST WebBook, 24 points (10–150 °C, 9–30 MPa) | every point within 1 % | largest difference **0.003 %**: pass |
| Utsira and Skade, CO₂ Storage Atlas Norwegian North Sea (NPD 2011, p. 62) | within 0.5 % of 15.77 Gt | **15.78 Gt**: pass |
| SPE11B (11th SPE Comparative Solution Project, case B), 8 quantities vs 33 published submissions | all 8 inside the submissions' P10–P90 | **5 of 8** inside (8 of 8 inside the full range): **did not pass** |
| SPE11B on finer grids, each under its own rule set before its run | as above | 336 × 48 (25 m): **7 of 8** inside, partial (the miss: immobile CO₂ in Box A at 1000 years, 7.5 t against P10 9.5 t; checked: not an accounting or setting error); 504 × 72: **not scored** (open-DARTS stopped at the start of injection) |
| Class et al. (2009), Problem 1.1 (Table 8 of the accepted manuscript) | maximum leakage and its time within the 13 published codes' range (0.212–0.243 %, day 41–93) | KAI's own solver: **0.200 % at day 77**: **did not pass**; a finer grid under a later rule gives 0.207 % at day 67, still below. Leakage after 1000 days (0.116 %) and first arrival (day 8) are inside the published ranges |
| Reference case (synthetic aquifer, KAI-made, not a real site) | plume, pressure, trapping with P10–P90 | 6.3 Mt over 20 years; after 100 years plume 9.1 km² (P10–P90 8.5–9.5), caprock pressure rise ≤ 1.2 bar of 92 bar allowed, 20 % dissolved |

Where KAI falls outside on SPE11B (mobile and dissolved CO₂ at 50 years, immobile CO₂ at 1000 years), the coarse 50 m
cells are the likely cause: more CO₂ mixes into brine early. The rule is not loosened; the finer grids are in the next row and in the notebook.

## Run it

```
pip install numpy matplotlib nbformat nbconvert ipykernel
jupyter nbconvert --to notebook --execute 01_co2_benchmarks.ipynb
```

The notebook reads each SPE11B submission's `spe11b_time_series.csv` from DaRUS at run time (HTTP range requests on
the zips; nothing large is downloaded) and checks its SHA-256; a copy is kept in `data/spe11b/`, which is not in the
repository.

## Files

* `01_co2_benchmarks.ipynb`: every published number asserted;
* `results/co2_benchmarks.json`: kai-engine `kai-engine co2 publish` output (the `co2 benchmarks` file plus every SPE11B grid and Class 2009); `results/co2_reference_case.json`:
  the reference case run (`kai-engine reslab run`, spec in kai-engine `docs/co2/reference_case_spec.json`);
* `co2_tools.py`: small MIT helpers (reading the DaRUS files); `figures/`.

Simulated with open-DARTS 2.1.0 (GPL-3.0, run by the KAI engine as a separate program) using open-DARTS's SPE11b model
(Apache-2.0). KAI is not affiliated with SPE, TU Delft or the SPE11 organisers. See [DATA.md](DATA.md) and
[LICENCE.md](LICENCE.md).
