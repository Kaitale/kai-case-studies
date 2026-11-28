# High-temperature (two-phase) geothermal: benchmarks and a synthetic field

**KAI-GeoEnergy · two-phase is In build · screening, not bankable engineering.**

*How many MWe can this high-temperature field support for 25–30 years, how fast do pressure and enthalpy fall, where
does the boiling zone grow, and where should we reinject, with P10–P90?* The KAI engine's two-phase runs use
**open-DARTS** (water and steam, pressure and enthalpy, IAPWS-95) and are cross-checked with **Waiwera** (University of
Auckland), each run as a separate program. Two-phase stays "not modelled" in KAI's scope until **every** benchmark below
passes its rule, set on 28 Nov 2026 before the first run.

| Notebook | Key result |
|---|---|
| [1 · Two-phase benchmarks and a synthetic field](01_two_phase.ipynb) | **3 of 10** two-phase benchmarks pass; open-DARTS agrees with Waiwera on the same 2-D two-phase problem. Synthetic field: **10.1 MWe** (P50) gross at the start and **10.1 MWe** after 30 years, 6 ensemble members. *Simulated* |

![MWe and flowing enthalpy, synthetic field](figures/tp_synthetic.png)

## The benchmarks (rules set before running; failures shown)

The problems of the 1980 Stanford / US DOE Geothermal Model Intercomparison Study (SGP-TR-42), as encoded with the
participants' digitised results by the Waiwera developers. Waiwera runs each input first; its output gives the exact
mesh, which open-DARTS then runs. The error is the largest distance outside the band of the reference curves.

| Benchmark | Errors against the rule | |
|---|---|---|
| Avdonin (1964): cold water into a hot reservoir (MIS problem 1) | temperature profile at 1e9 s (degC): 0.4311 (rule 0.5); temperature at r = 37.5 m over time (degC): 1.211 (rule 0.5) | **fail** |
| MIS problem 2b: radial two-phase production (30 bar, Sl 0.65) | pressure at r = 0.5 and 1 m vs t/r^2 (rel): 0.02901 (rule 0.02); liquid saturation at r = 0.5 and 1 m vs t/r^2 (abs): 0.00388 (rule 0.03) | **fail** |
| MIS problem 2c: radial flashing front (90 bar, 300 degC liquid) | pressure at r = 0.5 and 1 m vs t/r^2 (rel): 0.07298 (rule 0.035); liquid saturation at r = 0.5 and 1 m vs t/r^2 (abs): 0.02153 (rule 0.05) | **fail** |
| MIS problem 4: 1-D vertical boiling column with drainage and cold recharge (40 years) | pressure at 550, 1050, 1550, 1950 m (rel): 0.05324 (rule 0.03); liquid saturation at 1050, 1550, 1950 m (abs): 0.02901 (rule 0.05); produced (flowing) enthalpy (rel): 0.0257 (rule 0.03) | **fail** |
| MIS problem 5a: 2-D areal two-phase reservoir, production only (10 years) | production block pressure (rel): 0.00655 (rule 0.03); production block temperature (degC, abs): 0.3076 (rule 3); produced (flowing) enthalpy (rel): 0.00182 (rule 0.03); total steam in place (rel): 0.442 (rule 0.1) | **fail** |
| MIS problem 5b: 2-D areal two-phase reservoir with reinjection of 80 degC water from year 1 | production block pressure (rel): 0.00621 (rule 0.03); production block temperature (degC, abs): 0.5509 (rule 3); produced (flowing) enthalpy (rel): 0.00212 (rule 0.03); injection block pressure (rel): 0.00103 (rule 0.03); total steam in place (rel): 0.5355 (rule 0.1) | **fail** |
| MIS problem 6: 3-D two-phase reservoir, production from a corner block (rising rates, 6.8 years) | production block pressure (rel): 4.339 (rule 0.05); production block vapour saturation (abs): 0.3109 (rule 0.05); produced (flowing) enthalpy (rel): 0.3671 (rule 0.05) | **fail** |
| open-DARTS against Waiwera on the same 2-D two-phase problem (MIS 5b inputs) | production block pressure (rel): 0.00254 (rule 0.02); production block vapour saturation (abs): 0.02226 (rule 0.03); produced (flowing) enthalpy (rel): 0.00444 (rule 0.02) | pass |
| KAI saturation and flash table against IAPWS-IF97 (CoolProp, development only) | saturation pressure 100-350 degC (rel): 3.13e-08 (rule 0.001); saturated liquid and vapour enthalpy (rel): 3.801e-08 (rule 0.001) | pass |
| Single-flash MWe arithmetic against a hand calculation | MWe (rel): 0 (rule 1e-09) | pass |

Waiwera's own scores on the same inputs are in `results/tp_benchmarks.json` (each entry's note): on several problems it
misses the same rule, so part of the misses are the coarse 1980 meshes and the digitised curves, not the engine alone.
The rules stay as they were.

## The synthetic field

Made up by KAI from textbook ranges (Grant and Bixley 2011; DiPippo 2016; Stefansson 1997): 15 × 10 × 8 cells of
200 × 200 × 100 m from 800 m depth, 270 °C liquid at 60 bar at the top, 10 mD (log-normal, σ ln k 0.6), four producers
at 25 kg/s, the separated brine reinjected at the separator (7 bar), open sides. In this field the reservoir stays
liquid (no boiling zone forms) and steam forms at the separator. **It is not any real field and uses no field's data.**

What it does not do yet: no gases (CO₂, H₂S), chemistry or scaling; producers have an assumed flowing gradient, not a
wellbore model; the start is boiling-point-for-depth, not a calibrated natural state.

## Files

See [DATA.md](DATA.md) and [LICENCE.md](LICENCE.md).
