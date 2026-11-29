# Utah FORGE well tests: minifracs and a stimulation falloff, read by the KAI Well Test Studio

**KAI-GeoEnergy · Well Test Studio · tested in the open on public U.S. Department of Energy data (CC BY 4.0).**

A well test measures the rock at reservoir scale: permeability-thickness, skin, boundaries and, from a minifrac or
DFIT, the closure pressure, which is the estimate of the minimum horizontal stress (Shmin). This case asks whether the
studio reads real FORGE tests the way the operators' own reports do.

| Notebook | Question | Key result |
|---|---|---|
| [1 · FORGE well tests](01_forge_well_tests.ipynb) | Do the studio's ISIP and G-function closure agree with the 16B(78)-32 minifrac report (GDR 1596)? Does it agree that the 16A(78)-32 stage 1 falloff shows no closure (GDR 1408)? | ISIP within 3 % of the report in **15 of 15** cycles matched (median 0.2 %). Closure within 5 % in **10 of 12** cycles where the studio picks one (median 0.49 %); MF-2/1 (**−6.9 %**) and MF-4/3 (**−5.7 %**) fall outside, and in 3 cycles it picks none. 16A stage 1: **no closure**, as in GDR 1408; surface ISIP 3,994 psi against 4,019 psi published (**−0.6 %**) |

![G·dP/dG for every minifrac cycle and the 16A stage 1 falloff](figures/forge_gfunction.png)

![Studio minus report, ISIP and closure, per cycle](figures/forge_misfit.png)

## How it was done

* `build_data.py` turns the GDR downloads (`data/raw/`, not committed, SHA-256 in [DATA.md](DATA.md)) into the clean
  CSVs in `data/`.
* The KAI portal's `scripts/welltest-forge.mjs` runs the Well Test Studio's library (`lib/welltest/dfit.ts`: ISIP by
  a short extrapolation in G, the G-function with G·dP/dG, closure where the pressure leaves the straight line) on
  every cycle and writes `results/welltest_forge.json`.
* [The notebook](01_forge_well_tests.ipynb) checks that file against the CSVs (SHA-256) and the published numbers in
  [PUBLISHED.md](PUBLISHED.md) (each quoted with its page), and asserts every number above.
* The thresholds (ISIP within 3 %, closure within 5 %, and "agree" on 16A meaning no closure on the G plot) were set
  before the data were analysed. `results/welltest_benchmarks.json` is the studio's benchmark run (13 of 15 pass the
  rules set before their first run; the two that fail are shown on the benchmarks page. Their rules were mis-set,
  so on 29 Nov 2026 corrected rules were added as two new benchmarks, committed before their own first run: both
  pass. The failed ones are kept unchanged).

## What it does not show

* The report's best Shmin (0.6 psi/ft from the MF-2 ISIP) and its cooling adjustment (to 0.8 or 0.94 psi/ft) are the
  authors' judgement; the studio gives the picks, not that judgement.
* Most report closures lie within about 1 % of their ISIPs, so the closure comparison adds less than it seems.
* Two report cycles (MF-6/3, MF-7/1) could not be matched in the labelled record (no shut-in with that cycle's
  volume within 20 %).
* 16A stage 1 is a surface record; the CSM permeability (0.492 mD from linear flow on a bottom-hole pressure) is not
  reproduced, because the bottom-hole conversion is not stated in the source.
* The 58-32 tests (GDR 1109) are in `data/` but not interpreted: the gauge depth is not stated in the submission.
* The 2019 58-32 tests (GDR 1149, "Utah FORGE: Well 58-32 Stimulation Data", CC BY 4.0 on its page, read on
  29 November 2026) are not interpreted either: the page names Pason surface instruments and Spartek memory gauges
  (one "below the packer") but gives no gauge depth, so the comparison was not started.

No partnership with Utah FORGE or the U.S. Department of Energy is implied; the data are public.
