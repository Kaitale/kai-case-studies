# Utah FORGE: what a geothermal well pair in hot granite will deliver

**KAI-GeoEnergy · KAI Reservoir Lab · tested in the open on public U.S. Department of Energy data.**

Utah FORGE is the U.S. Department of Energy's field laboratory for enhanced geothermal systems (EGS), near Milford,
Utah: hot granitoid under basin fill, deep deviated wells, stimulation and circulation tests. Its data are public on
the DOE Geothermal Data Repository (GDR) under CC BY 4.0. This case builds the site model in the KAI Reservoir Lab and
asks the question a geothermal client pays for: *what will a well pair deliver over 30 years, with an honest P10–P90?*

| Notebook | Question | Key result |
|---|---|---|
| [1 · Structure and temperature](01_structure_and_temperature.ipynb) | Where is the hot granitoid, how hot is it, and does the 3-D temperature model hold at the deep well? | The granitoid lies **533–1,911 m** below ground across the 2.5 × 2.5 km site and **985 m** at well 58-32. The temperature model matches the 2018 log of 58-32 to **1.7 °C** RMSE (bias +1.4 °C; not a blind test). **7.9 km³** of granitoid is hotter than 175 °C inside the model volume |
| [2 · Fractured granite ensemble](02_fractured_granite_ensemble.ipynb) | What do the 58-32 image log and the FORGE fracture models say, and what survives the 2024 circulation test? | The FMI log gives **3.65 fractures/m** (P32 ≈ **11 m²/m³** with the reference-DFN orientations). Taken as in-situ apertures, the FMI apertures make the well pair **72 ×** easier to circulate than measured. Calibrated on the August 2024 test, the stimulated fractures carry about **0.13 ×** (P10–P90 0.06–0.15) the apertures of the 2024 DFN |
| [3 · A well pair over 30 years](03_doublet_30_years.ipynb) | What would 16A(78)-32 / 16B(78)-32 deliver at 10–80 kg/s for 30 years? | Not fitted, the model predicts the August 2024 recovery (**94 %**, P10–P90 91–96 %, measured 93 %) but not the produced temperature (+13 °C after a wellbore estimate) or the April test. Only **10 kg/s** stays pressure-feasible: produced temperature **214 → 130 °C** (P10–P90 116–148) in 30 years, heat **6.4 → 2.9 MWth**, thermal breakthrough after **1.35 ± 0.11 years** (grid-converged, median member; ensemble 0.9–2.6 years on 35 m cells, about 25 % late). *Simulated* |
| [4 · Checks and the upscaling check](04_upscaling_check.ipynb) | Is the temperature misfit in the wellbore? Do the tracers agree? Which rates are feasible with pressure-dependent apertures? Does a coarse model change the answer? | A wellbore model accounts for **13 °C** of the misfit; **+11 °C** (P10–P90 10–13) is left at the bottom hole. Tracers arrive in **4.5–10.5 h**, against minutes in the model: the transport porosity is **23–55 ×** the pressure-fitted one. With Barton–Bandis apertures the highest feasible rate is **9.7 kg/s** (9.3–10.5). On 70 m cells the usual coarse model is **+11 °C** optimistic at 30 years (P10–P90 +3 to +14). KAI global + near-well upscaling, not recalibrated, is **+2 °C** (0 to +5). Early breakthrough is unreliable on 70 m cells either way. *Simulated* |
| [5 · Decision chart](05_decision_chart.ipynb) | This well pair is a test bed, not a power plant: what spacing would a 30-year doublet need? | To keep ≥ 198.6 °C for 30 years: about **320 m** at 10 kg/s (P10 case 470 m), **630 m** at 20 kg/s (780 m), and more than 800 m at 40 kg/s and above. With the temperature model corrected at the wells (notebook 7) the threshold becomes ≥ 192.4 °C: about **320 m** at 10 kg/s (P10 case 460 m) and **620 m** at 20 kg/s (780 m); held-out error 9.7 °C RMSE. Sobol (before the correction): rate and spacing first, then the thickness of the stimulated network. *Surrogate of simulated proxy runs*; held-out error 10 °C RMSE |
| [6 · Phase 5 follow-ups](06_phase5_followups.ipynb) | Does local thermal non-equilibrium explain the last +11 °C? Does a front correction fix coarse-model breakthrough? Is there a local Shmin? Does the 16B gauge (GDR 1608) agree with the temperature model? | A dual-continuum (LTNE) model, refitted to the August pressures, leaves **+4.5 °C** (−2.2 to +10.8) of the 11 °C; the 16B gauge says the temperature model is about **+6 °C** hot there. The front correction **fails** the rule set in advance (corrected breakthrough 11–20 % early), so coarse-model breakthrough is not quoted. No closure at 16A (GDR 1408); with the 16B minifracs (GDR 1596) the highest rate is **< 5**, **11.8** or **16.2 kg/s** (as measured / cooling-adjusted mid / high) against **9.6** with GDR 1222. *Simulated* |
| [7 · Temperature model, corrected](07_geotherm_correction.ipynb) | Is the FORGE temperature model right at the wells, and what changes when the forecasts correct for it? | Blind against the 16A log of August 2021 (GDR 1421), the model is **+5.9 °C** hot in the 16A open hole and **+8.2 °C** at the depths where 16B produces. The local correction is **+5.9 °C** (P10–P90 5.1–6.7) on average between the wells. With it, the start at 10 kg/s falls **213.7 → 206.8 °C**, the 30-year temperature **129.2 → 126.5 °C** (113.5–142.9), heat after 30 years **2.9 → 2.8 MWth**, and the August 2024 misfit **+11.2 → +4.4 °C** (2.7–5.9). The pressure limit hardly moves (GDR 1222: **9.8 kg/s**); with the 16B minifracs as measured it is **4.9 kg/s** (3.6–6.1). *Simulated* |
| [8 · Tracer versus heat](08_tracer_versus_heat.ipynb) | Does the tracer misfit change the heat results? (pass rule [08_PASS_RULE.md](08_PASS_RULE.md), committed before the run) | Matching the 2024 tracers (first detection 4.5–10.5 h, GDR 1701) needs a transport aperture **53–127 ×** the pressure-fitted one (ensemble P50s), with heat conducting out of the rock blocks (dual continuum). The 30-year temperature holds (within **2.5 °C** of the published case at 5, 10 and 20 kg/s) but thermal breakthrough comes **49–87 %** earlier: **the rule fails**, so "barely changes the heat results" is withdrawn. The transport aperture alone changes almost nothing (≤ 0.06 °C, ≤ 3 %); the change comes from the heat model. Also: the decision chart's trained range (**100–600 m**, its full-run checks) and the 16A/16B distance (**96 m**, 90–101 m, along the open intervals). *Simulated* |
| [9 · Dual-continuum forecasts](09_dual_continuum.ipynb) | What do the forecasts say when heat has to conduct out of the rock blocks, and when does cold water break through? (definitions and pass rule [09_PASS_RULE.md](09_PASS_RULE.md), committed before the run) | Since 29 Nov 2026 the published forecasts use the dual-continuum heat model of notebook 8. At 10 kg/s the produced water starts at **206.9 °C**, is **193.5 °C** after one year and **126.0 °C** after 30 years (P10–P90 112.6–140.8; before: 126.5); heat **5.64 → 2.76 MWth**. Two times, always together: the produced water has cooled 5 % after **0.47 years** (0.17–1.28); the rock at the producer, water and blocks mixed, after **1.47 years** (0.78–2.11; published before: 1.77). Like for like the breakthrough **moved**: -10 %, -17 % and -24 % at 5, 10 and 20 kg/s (rule: within 15 %; fails at 10 and 20 kg/s). The transport aperture does not matter (pass). The pressure limits come out higher on this model (regional gradient **14.9 kg/s**, before 9.8; 16B minifracs **7.0 kg/s**, before 4.9) because the apertures fitted to the same August pressure are 1.13 × wider; the case keeps the lower limits as its headline. Decision chart: new full-run checks (rule [09_DECISION_RANGE_RULE.md](09_DECISION_RANGE_RULE.md)) **pass at 75 m** and **fail at 800 m**, so the trained range is **75–600 m**. *Simulated* |

![Depth to the granitoid and a section through 58-32](figures/forge_structure.png)

![The temperature model against the 58-32 log](figures/forge_58_32_check.png)

![Median member against the August 2024 circulation test (simulated vs measured)](figures/forge_validation_2024.png)

![Produced temperature and heat power over 30 years, P10–P90 (simulated)](figures/forge_30_years.png)

![Which rates fit under Shmin, fixed and Barton–Bandis apertures (simulated)](figures/forge_rates_feasible.png)

![The upscaling check: 70 m against 23.3 m, one dot per member (simulated)](figures/forge_upscaling.png)

![Decision chart: spacing × rate against the 30-year temperature (surrogate)](figures/forge_decision_chart.png)

![Tracer-matched transport aperture against the published case (simulated)](figures/forge_tracer_vs_heat.png)

## Data

All from the GDR, CC BY 4.0 (details and DOIs in [LICENCE.md](LICENCE.md)):

* **3-D model export** (GDR 1205): lithology (granitoid / basin fill) on 137,500 cells of 50 m, and temperature,
  pressure and depth at 145,656 nodes, from Seequent Leapfrog Geothermal.
* **Well 58-32 temperature log**, 8 November 2018 (GDR 1101).
* **Surveyed well heads**, December 2021 (GDR 1358).
* **58-32 FMI fracture picks** (GDR 1299): depth and apertures of 147 fractures.
* **FORGE 2024 discrete fracture network** (GDR 1646, Finnila and Jones): the 16A(78)-32 / 16B(78)-32 trajectories, four
  natural-fracture sets (orientation, size) and the connected DFN of the stimulated reservoir.
* **2024 circulation tests**: the extended test of 8 Aug – 5 Sep 2024 (GDR 1683) and the 9-hour test of 27 April 2024
  (GDR 1611).
* **16A temperature log of 16 August 2021** (GDR 1421) and the **16B minifrac LAS files** (GDR 1570), phase 6.
* **2024 nanoparticle tracers** (GDR 1701, QuantumPro; DOI 10.15121/2507443): ten tracers injected into 16A during the
  August test and sampled at 16B.
* **16B fibre temperatures** (GDR 1721, Neubrex DTS), 4 August and 12–16 August 2024.
* The SHmax direction (N25E, N10E–N40E) and the minimum-stress gradient are quoted from the FORGE stress summary in
  GDR 1222.

`data/` holds only derived values: `forge_model.npz` (granitoid flag, temperature, pressure and depth as float32; the
grid's map transform), `well_58_32_log_2018.csv` (the log every 5 m) and `wells.csv`; for notebooks 2 and 3
`fmi_58_32.csv`, `trajectories_16A_16B.csv` (every 10 m), `natural_fracture_poles.csv`, `stimulated_dfn.csv`,
`circulation_2024_aug_daily.csv` and `circulation_2024_summary.json`; for notebooks 4 and 5
`tracers_2024_circulation.csv`, `dts_16B_2024.csv` and `dts_16B_2024_deep.json`; for notebook 7 `temp_16A_gdr1421_5m.csv`. `rebuild_data.py` downloads the
GDR files into `gdr_cache/`, checks their SHA-256 and rebuilds `data/` byte for byte.

## Method

`forge_tools.py` (MIT) holds the shared functions: the GDR download with checksum, the Leapfrog and LAS readers, the
local-to-UTM fit, the granitoid surface, interpolation along a well and isotherm depths. The KAI engine builds the same
model from the raw files on its own grid (`kai-engine reference forge`); its results are in
`results/kai_engine_results.json`, and notebook 1 stops if the two disagree.

Notebooks 2 and 3 show the KAI engine's fractured-granite runs (`kai-engine reference forge-pair`; results in
`results/kai_engine_phase3.json` and `results/forge_pair_fields.npz`). The fractures are an **equivalent continuum**:
each fracture adds its Oda permeability tensor to the cells it crosses (35 m cells, 1,050 × 630 × 630 m around the open
intervals). Natural fractures come from the FMI density with the reference-DFN orientations and sizes; the stimulated
network is the GDR 1646 connected DFN. Each of 20 ensemble members varies fracture density, natural aperture, set
orientation and the spread of stimulated apertures, and calibrates one factor on the stimulated apertures to the
August 2024 injection pressure. Flow and heat use a two-point-flux solver with flux-limited (TVD) heat advection.
Breakthrough times are checked on three grids (52.5, 35, 23.3 m) and quoted grid-converged with their error.
The notebooks recompute the data-derived numbers with `forge_tools.py` and stop if the engine disagrees or a published
number changes. All model numbers are **simulated**.

Notebooks 4 and 5 show the phase 4 runs (`kai-engine reference forge-phase4`; results in
`results/kai_engine_phase4.json`). They add four things:
* a wellbore model (Hasan–Kabir heat loss, single-phase friction);
* Barton–Bandis apertures on the stimulated fractures;
* a full-tensor option;
* KAI global plus near-well upscaling.

They also add a proxy doublet tied to the FORGE ensemble, a Gaussian-process surrogate with its held-out error, and
Sobol indices. Surrogate values are labelled as such. `make_notebooks_phase4.py` builds the two notebooks.

Notebook 6 shows the phase 5 runs (`kai-engine reference forge-phase5 --phase4 results/kai_engine_phase4.json`;
results in `results/kai_engine_phase5.json`). It re-runs the phase 4 members unchanged and adds:
* a dual-continuum (fracture water + eight matrix shells, MINC-like) heat model with local thermal non-equilibrium;
* a thermal time-of-flight front correction for coarse models, benchmarked against the fine runs with a pass rule set in advance;
* feasibility against the 16B minifrac Shmin (GDR 1596) beside GDR 1222;
* the GDR 1608 gauge in 16B as a static temperature check (with its °C to °F switch on 2 April 2024 handled).
`make_notebooks_phase5.py` builds it.

Notebook 8 shows the phase 7 D runs (`kai-engine reference forge-phase7d --phase4 results/kai_engine_phase4.json --phase5 results/kai_engine_phase5.json --phase6 results/kai_engine_phase6.json`; results in `results/kai_engine_phase7d.json`, run id inside). Each phase 6 member keeps its pressure-fitted (hydraulic) aperture and gets a separate transport/storage aperture b_t = f · b_h, matched to the 2024 tracer arrival, with the phase 5 dual-continuum heat model; the 30-year doublet is re-run at 5, 10 and 20 kg/s and scored against the published case by the rule in `08_PASS_RULE.md`. `make_notebooks_phase7d.py` builds it.

Notebook 9 shows the dual-continuum publication runs (`kai-engine reference forge-dual --phase4 results/kai_engine_phase4.json --phase6 results/kai_engine_phase6.json --phase7d results/kai_engine_phase7d.json`; results in `results/kai_engine_dual.json`, run id inside; and `kai-engine reference forge-decision-checks --phase6 results/kai_engine_phase6.json`, results in `results/kai_engine_decision_checks.json`). The model is exactly notebook 8's; each member's tracer-matched transport aperture and refitted hydraulic aperture are read from the notebook 8 results, and the run must reproduce them. It adds the mixed temperature at the producer (fracture water and rock blocks by heat capacity) and reports two times: first cooling of the produced water and thermal breakthrough on the mixed temperature, under the definitions and rule in `09_PASS_RULE.md`. Notebooks 7 and 8 stay as they were. `make_notebooks_dual.py` builds it.

Notebook 7 shows the phase 6 runs (`kai-engine reference forge-phase6 --phase4 results/kai_engine_phase4.json --phase5
results/kai_engine_phase5.json`; results in `results/kai_engine_phase6.json`, run id inside). It recomputes the
model-versus-log check along 16A from `data/temp_16A_gdr1421_5m.csv`, shows the correction and its check against the
16B gauge, and every forecast before and after. The same results file is what the Reservoir Lab copilot cites when it
answers questions on this case. `make_notebooks_phase6.py` builds it.

## Limits

* The temperature model is the source's, not a KAI interpretation. 58-32 was used to build it, so the log comparison
  checks consistency, not predictive skill. Its accuracy away from the deep wells is not tested here.
* The stresses are the depth gradients defined in the source workbook, not a stress model.
* 50 m cells place the granitoid contact to ±25 m.
* Phase 3: equivalent continuum with a diagonal permeability per cell; fracture apertures do not change with pressure or
  temperature and no new fractures form, so rates above 10 kg/s are what-if results (not pressure-feasible); no wellbore
  model; single-phase water; one calibration test. See the limits at the end of notebooks 2 and 3.
* Phase 4:
  * Water and rock share one temperature in each cell, which may explain the remaining +11 °C.
  * Barton–Bandis uses assumed stiffness and closure, with σn = Shmin. Fractures do not grow, slip or open thermally.
  * The 16B DTS fails an energy-balance check and is not used to fit.
  * The decision chart rests on a proxy that assumes stimulation scales with spacing. Its values are surrogate values,
    with a 10 °C held-out error. Its trained range is 75–600 m (the full-run checks of notebooks 8 and 9; the 800 m check
    failed its rule); outside it the chart is extrapolated, and everywhere it assumes a connected stimulated network like
    today's at that spacing.
* Phase 7 D: with the tracer matched, breakthrough comes 49–87 % earlier than the published forecasts (notebook 8); the
  30-year temperatures hold within 2.5 °C. Read the published breakthrough times as optimistic.
* Dual-continuum forecasts (notebook 9, the published forecasts since 29 Nov 2026): the mixed temperature behind
  "thermal breakthrough at the producer" is a model quantity that no well measures; the produced water cools earlier and
  is always shown beside it. The spacing of the flowing fractures (not measured directly) sets how early. The higher
  pressure limits of this model rest on apertures fitted to one 30-day test, so the case keeps the lower ones as its
  headline. The decision chart was not re-tied to this model.

## What this becomes in KAI

The model is the starting point of the KAI Reservoir Lab's geothermal workflow: a fractured-granite ensemble, a 30-year
well-pair forecast with P10–P90, and an audit of how much coarse models change the answer.

*Credit: Utah FORGE, U.S. Department of Energy, via the Geothermal Data Repository (OpenEI), CC BY 4.0.*
