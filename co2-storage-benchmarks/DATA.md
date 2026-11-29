# Data

| Source | Licence | Used for | SHA-256 |
|---|---|---|---|
| SPE11 CSP submitted results, DaRUS doi:10.18419/DARUS-4750 (Nordbotten, Fernø, Flemisch et al.), each SPE11B submission's `spe11b_time_series.csv` (33 files; `pau-inria1` left out under KAI's data rules) | CC BY 4.0 | the submissions' spread | per file in `results/co2_benchmarks.json` → `spe11b.participants.files[].csv_sha256` |
| SPE11 CSP repository, `evaluation/spe11b_facies.npy` (github.com/Simulation-Benchmarks/11thSPE-CSP) | CC0-1.0 | boxes, seal facies and boundary volumes in KAI's run | `ebf07981de9170b3f7ad71e4dd2ff977ba95e7326ac48984a9a78162cd8aa551` |
| NIST Chemistry WebBook, SRD 69, CO₂ isobars at 9, 15 and 30 MPa (fetched 28 Nov 2026) | NIST Standard Reference Data, quoted with the source | 24 check points (in `results/co2_benchmarks.json` → `eos.points`) | — (24 numbers, quoted) |
| CO₂ Storage Atlas Norwegian North Sea (Norwegian Petroleum Directorate, 2011), p. 62, Utsira Formation and Skade row | Norwegian Offshore Directorate content, free use with date, reference and link (NLOD), https://sodir.no/en/about-us/use-of-content/ | capacity reference case (3 numbers) | — (3 numbers, quoted) |
| `results/co2_benchmarks.json` | CC BY 4.0 (this case) | | `254b1308491a72533143cf01af6404a23e3e60ffb982e2ce72f5c4d91e277673` |
| `results/co2_reference_case.json` | CC BY 4.0 (this case) | | `b6ed4f7b9049bd2c0e5361e1ceadc5695ea38a2e8c3a4f5bed99d812a40becde` |

Citations: Nordbotten, J. M. et al. (2024), The 11th Society of Petroleum Engineers Comparative Solution Project:
Problem Definition, SPE Journal 29(05), doi:10.2118/218015-PA. Span, R. and Wagner, W. (1996), J. Phys. Chem. Ref.
Data 25, 1509–1596, doi:10.1063/1.555991. Goodman, A. et al. (2011), IJGGC 5, 952–965, doi:10.1016/j.ijggc.2011.03.010.

* Class et al. (2009) Table 8 values: the authors' accepted manuscript, University of Stuttgart OPUS, doi:10.18419/opus-17748 (open access), copied into kai-engine `docs/co2/BENCHMARK_RULES.md` and carried in `results/co2_benchmarks.json` (`class2009.table8`).
