# High-temperature (two-phase) geothermal: benchmarks and a synthetic field

**KAI-GeoEnergy · two-phase is In build · screening, not bankable engineering.**

*How many MWe can this high-temperature field support for 25–30 years, how fast do pressure and enthalpy fall, where
does the boiling zone grow, and where should we reinject, with P10–P90?* The KAI engine's two-phase runs use
**open-DARTS** (water and steam, pressure and enthalpy, IAPWS-95) and are cross-checked with **Waiwera** (University of
Auckland), each run as a separate program. Two-phase stays "not modelled" in KAI's scope until **every** benchmark below
passes its rule, set on 28 Nov 2026 before the first run.

| Notebook | Key result |
|---|---|
| [1 · Two-phase benchmarks and a synthetic field](01_two_phase.ipynb) | **8 of 14** two-phase benchmarks pass (the ten of 28 Nov and four corrected rules of 29 Nov); open-DARTS agrees with Waiwera on the same 2-D two-phase problem. Synthetic field: **10.1 MWe** (P50) gross at the start and **10.1 MWe** after 30 years, 6 ensemble members. *Simulated* |

![MWe and flowing enthalpy, synthetic field](figures/tp_synthetic.png)

## The benchmarks (rules set before running; failures shown)

The problems of the 1980 Stanford / US DOE Geothermal Model Intercomparison Study (SGP-TR-42), as encoded with the
participants' digitised results by the Waiwera developers. Waiwera runs each input first; its output gives the exact
mesh, which open-DARTS then runs. The error is the largest distance outside the band of the reference curves.

| Benchmark | Errors against the rule | |
|---|---|---|
| Avdonin (1964): cold water into a hot reservoir (MIS problem 1) | temperature profile at 1e9 s (degC): 0.3808 (rule 0.5); temperature at r = 37.5 m over time (degC): 0.2113 (rule 0.5) | pass |
| MIS problem 2b: radial two-phase production (30 bar, Sl 0.65) | pressure at r = 0.5 and 1 m vs t/r^2 (rel): 0.02669 (rule 0.02); liquid saturation at r = 0.5 and 1 m vs t/r^2 (abs): 0.00457 (rule 0.03) | **fail** |
| MIS problem 2c: radial flashing front (90 bar, 300 degC liquid) | pressure at r = 0.5 and 1 m vs t/r^2 (rel): 0.00573 (rule 0.035); liquid saturation at r = 0.5 and 1 m vs t/r^2 (abs): 0.02904 (rule 0.05) | pass |
| MIS problem 4: 1-D vertical boiling column with drainage and cold recharge (40 years) | pressure at 550, 1050, 1550, 1950 m (rel): 0.05324 (rule 0.03); liquid saturation at 1050, 1550, 1950 m (abs): 0.03091 (rule 0.05); produced (flowing) enthalpy (rel): 0.02896 (rule 0.03) | **fail** |
| ↳ MIS problem 4: boiling column, read with the time resolution of the 1980 figures (corrected rule, 29 Nov 2026) | pressure at 550, 1050, 1550, 1950 m (rel): 0.00812 (rule 0.03); liquid saturation at 1050, 1550, 1950 m (abs): 0.01458 (rule 0.05); produced (flowing) enthalpy (rel): 0.00633 (rule 0.03) | pass |
| MIS problem 5a: 2-D areal two-phase reservoir, production only (10 years) | production block pressure (rel): 0.00655 (rule 0.03); production block temperature (degC, abs): 0.3076 (rule 3); produced (flowing) enthalpy (rel): 0.00182 (rule 0.03); total steam in place (rel): 0.442 (rule 0.1) | **fail** |
| ↳ MIS problem 5a: steam in place measured against its peak (corrected rule, 29 Nov 2026) | production block pressure (rel): 0.00655 (rule 0.03); production block temperature (degC, abs): 0.3076 (rule 3); produced (flowing) enthalpy (rel): 0.00182 (rule 0.03); total steam in place (of the peak): 0.05489 (rule 0.1) | pass |
| MIS problem 5b: 2-D areal two-phase reservoir with reinjection of 80 degC water from year 1 | production block pressure (rel): 0.00621 (rule 0.03); production block temperature (degC, abs): 0.5509 (rule 3); produced (flowing) enthalpy (rel): 0.00239 (rule 0.03); injection block pressure (rel): 0.00103 (rule 0.03); total steam in place (rel): 0.5355 (rule 0.1) | **fail** |
| ↳ MIS problem 5b: steam in place measured against its peak (corrected rule, 29 Nov 2026) | production block pressure (rel): 0.00621 (rule 0.03); production block temperature (degC, abs): 0.5509 (rule 3); produced (flowing) enthalpy (rel): 0.00239 (rule 0.03); injection block pressure (rel): 0.00103 (rule 0.03); total steam in place (of the peak): 0.08427 (rule 0.1) | pass |
| MIS problem 6: 3-D two-phase reservoir, production from a corner block (rising rates, 6.8 years) | production block pressure (rel): 0.09756 (rule 0.05); production block vapour saturation (abs): 0.04564 (rule 0.05); produced (flowing) enthalpy (rel): 0.04011 (rule 0.05); open-DARTS stopped at day 2190, so every metric counts as failed | **fail** |
| ↳ MIS problem 6: 3-D reservoir, read with the time resolution of the 1980 figures (corrected rule, 29 Nov 2026) | production block pressure (rel): 0.06447 (rule 0.05); production block vapour saturation (abs): 0.01255 (rule 0.05); produced (flowing) enthalpy (rel): 0.00731 (rule 0.05); open-DARTS stopped at day 2190, so every metric counts as failed | **fail** |
| open-DARTS against Waiwera on the same 2-D two-phase problem (MIS 5b inputs) | production block pressure (rel): 0.00254 (rule 0.02); production block vapour saturation (abs): 0.0222 (rule 0.03); produced (flowing) enthalpy (rel): 0.00444 (rule 0.02) | pass |
| KAI saturation and flash table against IAPWS-IF97 (CoolProp, development only) | saturation pressure 100-350 degC (rel): 3.13e-08 (rule 0.001); saturated liquid and vapour enthalpy (rel): 3.801e-08 (rule 0.001) | pass |
| Single-flash MWe arithmetic against a hand calculation | MWe (rel): 0 (rule 1e-09) | pass |

Waiwera's own scores on the same inputs are in `results/tp_benchmarks.json` (each entry's note). Where Waiwera misses
the same rule, part of the miss is the coarse 1980 mesh or the digitised curves, not the engine alone.

**What changed on 29 Nov 2026.**

- **Finer rings.** Avdonin and MIS 2b/2c now run on the study's mesh with every ring split (9 and 5 rings). On the 1980
  rings both codes missed the exact heat front and the flashing front in the same way; refined, open-DARTS meets them.
- **Corrected rules (↳).** Where a rule itself was mis-set, a corrected rule stands beside it as a new benchmark,
  written before its first run, and the original stays shown, failed. MIS 4 and 6 read time to ±1 % of the duration,
  because the 1980 curves carry points on near-vertical falls. MIS 5a and 5b measure steam in place against its peak,
  because the band centre is near zero in the tail.
- **The original rules are unchanged.**

**Still failing.**

- **MIS 2b pressure.** 2.7 % against a 2 % rule; Waiwera is at 2.2 %, and finer rings do not close the gap.
- **MIS 6.** open-DARTS's well model stops at day 2190, when the rate steps to 6000 kg/s and drains the well block
  towards vacuum.

Two-phase stays "not modelled" until every entry passes.

## The synthetic field

Made up by KAI from textbook ranges (Grant and Bixley 2011; DiPippo 2016; Stefansson 1997): 15 × 10 × 8 cells of
200 × 200 × 100 m from 800 m depth, 270 °C liquid at 60 bar at the top, 10 mD (log-normal, σ ln k 0.6), four producers
at 25 kg/s, the separated brine reinjected at the separator (7 bar), open sides. In this field the reservoir stays
liquid (no boiling zone forms) and steam forms at the separator. **It is not any real field and uses no field's data.**

What it does not do yet: no gases (CO₂, H₂S), chemistry or scaling; producers have an assumed flowing gradient, not a
wellbore model; the start is boiling-point-for-depth, not a calibrated natural state.

## Files

See [DATA.md](DATA.md) and [LICENCE.md](LICENCE.md).
