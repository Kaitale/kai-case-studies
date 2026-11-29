# KAI case studies on real data

**Water and energy models, tested in the open.** Before a KAI model runs on a client's borehole, sewer,
treatment plant or reservoir core, it is tested on real, openly licensed data. This repository publishes those tests as
step-by-step notebooks, with their data, so anyone can rerun them and check the results.

[**KAI Water & Energy**](https://www.kaiwaterenergy.com/) · [**KAI Academy: all tutorials**](https://www.kaiwaterenergy.com/academy.html) · [**Explore the cases on the KAI platform**](https://app.kaiwaterenergy.com/explore) · [**Start free**](https://app.kaiwaterenergy.com/portal?plan=hydrosaas:free) · [Contact](https://www.kaiwaterenergy.com/contact.html)

| Case | Data from | Question | Notebooks | Key result | On the platform |
|---|---|---|---|---|---|
| [Boreholes: pumping tests, a borehole model and 55 years of levels](netherlands-boreholes/) | Netherlands | What is under the borehole, how far will it draw down, and is it the pumping or the weather? | [1 · pumping tests (TTim)](netherlands-boreholes/01_pumping_tests_ttim.ipynb) · [2 · MODFLOW 6](netherlands-boreholes/02_borehole_model_modflow6.ipynb) · [3 · Pastas](netherlands-boreholes/03_pumping_or_weather_pastas.ipynb) | Trained on 1960–1999, levels for 2000–2015 predicted to **0.22 m** RMSE of monthly means (weather alone: 0.77 m) | [Boreholes case](https://app.kaiwaterenergy.com/demo/reference/boreholes) |
| [Pollution source tracing in a real sewer](denmark-bellinge-sewer/) | Denmark | Which manhole did the pollution come from? | [Tracer tests on the Bellinge network (EPA SWMM)](denmark-bellinge-sewer/01_source_tracing_bellinge.ipynb) | Right manhole named first in **58 %** of 53 blind releases with 5 sensors (random pick: 3 %) | [Bellinge case](https://app.kaiwaterenergy.com/demo/reference/bellinge) |
| [Effluent BOD soft sensor](treatment-plant-soft-sensor/) | An urban treatment plant (UCI open data) | Can outlet BOD5 be known on the day instead of five days later? | [Soft sensor from a turbidity/TSS probe](treatment-plant-soft-sensor/01_bod_soft_sensor.ipynb) | Typical error **4.4 mg/L**, against 7.4 for the last lab result and 5.5 for the typical value; a 3-day failure flagged on the day, though its size was underestimated | [Soft-sensor case](https://app.kaiwaterenergy.com/demo/reference/soft-sensor) |
| [Groningen Rotliegend core: rock typing, permeability from logs, REV and upscaling](netherlands-zeerijp-rotliegend/) | Netherlands (NLOG, well Zeerijp-3A) | Can rock types predict permeability, how well do logs do without core, and at what scale is permeability representative? | [1 · core QC and rock typing](netherlands-zeerijp-rotliegend/01_core_qc_rock_typing.ipynb) · [2 · permeability from logs, blind](netherlands-zeerijp-rotliegend/02_permeability_from_logs_blind_test.ipynb) · [3 · bedding, REV, upscaling](netherlands-zeerijp-rotliegend/03_bedding_rev_upscaling.ipynb) | Three rock types put **96 %** of 409 plugs within a factor of 3 (one trend: 77 %); logs alone, blind: **60 %**. Plugs show kv/kh ≈ 1, bed scale **0.003–0.05**; plugs cut in sandstone overstate vertical permeability **20–1,200×**. [Try it in the browser](https://www.kaiwaterenergy.com/plug-to-block-lab) | [KAI-Subsurface](https://www.kaiwaterenergy.com/kai-subsurface.html) |
| [Rhine–Meuse delta: facies between boreholes, tested blind](netherlands-rhine-meuse-heterogeneity/) | Netherlands (BRO boreholes, TNO GeoTOP) | What lies between boreholes, and how well can logs alone predict it? | [scripts](netherlands-rhine-meuse-heterogeneity/) | From-logs ensemble: **73 %** right facies on hidden boreholes; finds 48 % of hidden sand against 25 % for a nearest-borehole correlation. [Try it in the browser](https://www.kaiwaterenergy.com/heterogeneity-lab) | [KAI-Subsurface](https://www.kaiwaterenergy.com/kai-subsurface.html) |
| [River flow or rainfall: flood triggers from global data, tested on 14 river gauges](spain-guadalquivir-flood-triggers/) | Spain (CEDEX gauges, GloFAS, NASA POWER, Copernicus DEM) | Can a global flood model set a parametric flood trigger where there is no gauge? | [Global model against the gauges](spain-guadalquivir-flood-triggers/01_global_model_flood_triggers.ipynb) · [From trigger to flood map](spain-guadalquivir-flood-triggers/02_from_trigger_to_flood_map.ipynb) | The model's 10-year flood is **22 %** of the gauged one; at 1-in-5 a trigger in m³/s caught **6 of 60** flood years, the same trigger as a return period **30 of 60** (27 false payouts). Set four ways on river flow and rainfall: one level for all sites pays in 0–78 % of years from gauge to gauge; storm rainfall caught **23 of 60**, the October–April total **31 of 60**. Mapped with SFINCS, the biggest flood year (591 m³/s, **901 ha** under water) shrinks to **6 ha** read from GloFAS 4.0 in m³/s and to **130–303 ha** read from every index that paid. [Interactive case with a map](https://www.kaiwaterenergy.com/case-guadalquivir) | [KAI-Hydro](https://www.kaiwaterenergy.com/kai-hydro) · [KAI-River](https://www.kaiwaterenergy.com/kai-river) |
| [Utah FORGE: hot granite for enhanced geothermal](usa-utah-forge-geothermal/) | USA (DOE Geothermal Data Repository) | Where is the hot granitoid, how hot is it, and what will a well pair deliver over 30 years? | [1 · structure and temperature](usa-utah-forge-geothermal/01_structure_and_temperature.ipynb), [2 · fractured granite](usa-utah-forge-geothermal/02_fractured_granite_ensemble.ipynb), [3 · 30 years](usa-utah-forge-geothermal/03_doublet_30_years.ipynb), [4 · checks and upscaling](usa-utah-forge-geothermal/04_upscaling_check.ipynb), [5 · decision chart](usa-utah-forge-geothermal/05_decision_chart.ipynb), [6 · phase 5 follow-ups](usa-utah-forge-geothermal/06_phase5_followups.ipynb), [7 · temperature corrected](usa-utah-forge-geothermal/07_geotherm_correction.ipynb), [8 · tracer versus heat](usa-utah-forge-geothermal/08_tracer_versus_heat.ipynb), [9 · dual-continuum forecasts](usa-utah-forge-geothermal/09_dual_continuum.ipynb) | Granitoid **985 m** below ground at 58-32; temperature model within **1.7 °C** of the 2018 log. Calibrated on the 2024 circulation test, the model predicts its **93 %** recovery; only **10 kg/s** is pressure-feasible, cooling from **214 to 130 °C** in 30 years (P10–P90 116–148 °C; simulated). A test bed, not a power plant: a 30-year doublet would need about **320 m** spacing at 10 kg/s (surrogate). With the tracers matched, breakthrough comes **49–87 %** earlier (temperatures hold within 2.5 °C; notebook 8). Since 29 Nov the forecasts use the dual-continuum heat model: at 10 kg/s **207 → 126 °C** in 30 years, the produced water 5 % cooler after **0.5 years**, the rock at the producer after **1.5 years** (notebook 9) | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html) |
| [Reservoir Lab benchmarks: exact answers, scored in public](reslab-benchmarks/) | Analytical solutions; SPE10 (fetched, not redistributed); open-DARTS; USA (Utah FORGE, DOE GDR) | Does the KAI Reservoir Lab solver give the right answer where the answer is known? | [1 · every benchmark, recomputed](reslab-benchmarks/01_benchmarks.ipynb) | **9 of 9** pass rules set before running, **6 of 6** exact answers; breakthrough within **0.4 %** of open-DARTS; one phase 5 test that still **fails** shown | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/case-reslab-benchmarks) |
| [Utah FORGE well tests: minifracs and a stimulation falloff](usa-utah-forge-well-tests/) | USA (DOE Geothermal Data Repository) | Does the KAI Well Test Studio read real FORGE minifracs and a stimulation falloff the way the operators' reports do? | [1 · FORGE well tests](usa-utah-forge-well-tests/01_forge_well_tests.ipynb) | ISIP within 3 % of the 16B(78)-32 report in **15 of 15** cycles; G-function closure within 5 % in **10 of 12** (two outside, by −6.9 % and −5.7 %); **no closure** at 16A(78)-32 stage 1, as published | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html) |
| [High-temperature (two-phase) geothermal: benchmarks and a synthetic field](geothermal-two-phase/) | 1980 Stanford/DOE intercomparison problems; synthetic field (made up by KAI) | How many MWe can a boiling field support, and does the two-phase engine get the known answers? | [1 · two-phase benchmarks and a synthetic field](geothermal-two-phase/01_two_phase.ipynb) | **8 of 14** two-phase benchmarks pass rules set before running (five of the ten of 28 Nov, three of the four corrected rules of 29 Nov); open-DARTS agrees with Waiwera. *In build* | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html#high-temperature) |
| [Underground hydrogen storage: a worked example](h2-storage-kai-example/) | Synthetic store (made up by KAI) | How much hydrogen can a store cycle, how much comes back, and how pure? | [1 · hydrogen storage, worked example](h2-storage-kai-example/01_h2_storage.ipynb) | See the case README (numbers written from the engine output). *Screening; Preview: the published benchmark passed (see the next row)* | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html#hydrogen-storage) |
| [Underground hydrogen storage: the Hogeweg et al. (2022) benchmark](h2-storage-benchmark-hogeweg/) | TU Clausthal UHS Benchmark Study v1.0 (CC BY, downloaded at run time) | Does KAI's hydrogen storage runner match ECLIPSE and DuMux on a published benchmark? | [1 · UHS benchmark](h2-storage-benchmark-hogeweg/01_uhs_benchmark.ipynb) | H₂ recovery: Case I 38.20 / 98.05 %, Case II 37.33 / 97.93 %; all four inside the bands set before the run (*simulated*) | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy.html#hydrogen-storage) |
| [KAI Academy practice: boreholes and water points](academy-borehole-practice/) | Synthetic register; Canada (GWELLS); Uganda (WPDx) | Can you read a drilling log and trust a register? What makes a water point work? | [1 · reading drilling logs](academy-borehole-practice/01_reading_drilling_logs.ipynb) · [2 · water points in Uganda](academy-borehole-practice/02_water_points_uganda.ipynb) | Practice data: one invented register with real-world faults, then real open records | [KAI Academy](https://www.kaiwaterenergy.com/academy.html) |
| [Geomechanics benchmarks: coupled stress, subsidence and induced seismicity](geomech-benchmarks/) | Analytical solutions; McGarr (2014) Table 1; USA (Utah FORGE seismic catalogues, DOE GDR 1399 and 1674, fetched) | Does KAI's coupled geomechanics give the right answer where it is known, and how do its seismicity bounds compare with FORGE? | [1 · every benchmark, recomputed](geomech-benchmarks/01_geomech_benchmarks.ipynb) | **9 of 9** pass rules set before running; the McGarr bound held at FORGE; the seismogenic-index count **missed** its factor-3 rule (0.25× from 2022 to 2024; 0.42× and 0.15× from the 2022 campaign's own early stages), shown | [KAI-GeoEnergy](https://www.kaiwaterenergy.com/kai-geoenergy#geomechanics) |

![Fitted until 1999, predicted after: the Dutch groundwater record](docs/img/nl-blind-test.png)

## What is in each case

Every case folder holds:

* a **README** with the question, the data and its licence, the method, the results and their limits;
* **notebooks** that run from top to bottom, with every figure and table already rendered on GitHub;
* `data/`: the real input files, unchanged, with their SHA-256 checksums (see [DATA.md](DATA.md));
* `results/kai_engine_results.json`: the KAI engine's own published results, the same file that powers
  the interactive page on the platform. The borehole and soft-sensor notebooks end by comparing their own answer
  with it; the Bellinge notebook reproduces the network and tracer physics and presents the engine's blind-test
  results, because the source search itself is part of the engine.

The notebooks use open tools only: [TTim](https://github.com/mbakker7/ttim), [MODFLOW 6](https://github.com/MODFLOW-ORG/modflow6)
through [FloPy](https://github.com/modflowpy/flopy), [Pastas](https://github.com/pastas/pastas) and
[EPA SWMM 5](https://github.com/USEPA/Stormwater-Management-Model) through
[swmm-toolkit](https://github.com/pyswmm/swmm-python), and [lasio](https://github.com/kinverarity1/lasio), scikit-learn and SciPy for the subsurface case. Where a result depends on KAI's own engine (the
probabilistic source search and sensor placement in the Bellinge case), the notebook shows the engine's
published results and says so; the engine itself is not part of this repository.

## Run them yourself

```bash
git clone https://github.com/Kaitale/kai-case-studies.git
cd kai-case-studies
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
get-modflow :flopy --subset mf6                         # MODFLOW 6, for notebook 2 of the borehole case
jupyter lab
```

Python 3.11 or newer. Open a notebook from its own folder (the paths are relative to it). Each one runs in one
or two minutes on a laptop. A GitHub Actions workflow checks the data checksums and reruns every notebook each week
and on every change; the notebooks stop with an error if their key numbers drift from the published results.

## Part of KAI Academy

These notebooks are the free tutorials of [KAI Academy](https://www.kaiwaterenergy.com/academy.html), grouped there into
learning tracks with their level and running time. New tutorials are added here as each KAI product launches; KAI Academy
also runs hands-on courses on your own data.

## Using KAI on your own data

These cases are the public test bench. On the platform, the same models run on a client's own data:

* [**HydroSaaS**](https://www.kaiwaterenergy.com/hydrosaas.html): water intelligence for industrial parks and factories: water balance,
  pollutant loads and source tracing, borehole drawdown, effluent compliance (NEMA 2020).
* [**GroundWater Analyst**](https://www.kaiwaterenergy.com/groundwater-analyst.html): 3D groundwater models from borehole records.
* [**KAI-Hydro**](https://www.kaiwaterenergy.com/kai-hydro.html): parametric flood triggers tested against gauges, design floods, and flood and drought forecasts that end in a plain Normal, Watch or Warning.
* [**KAI-Subsurface**](https://www.kaiwaterenergy.com/kai-subsurface.html): core and log interpretation, rock typing and permeability prediction.
* [**KAI-GeoEnergy**](https://www.kaiwaterenergy.com/kai-geoenergy.html): geothermal, CO₂ and hydrogen storage models that keep the heterogeneity that matters.
* [All products and pricing](https://www.kaiwaterenergy.com/pricing.html), each with a free tier.

## Licences and citation

* **Code** in the notebooks: [MIT](LICENSE).
* **Text, figures and KAI result files**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), © 2026 KAI Water & Energy.
* **Data** keep their own licences (MIT, BSD-2-Clause and CC BY 4.0; the Dutch NLOG files are fetched from NLOG, not copied here); sources, licences and checksums are listed in
  [DATA.md](DATA.md), and the upstream licence texts are in [LICENSES/](LICENSES/).
  Please cite the original data authors when you use the data.

To cite this repository, see [CITATION.cff](CITATION.cff).

*KAI Water & Energy, Kampala, Uganda. Water, foreseen.*

