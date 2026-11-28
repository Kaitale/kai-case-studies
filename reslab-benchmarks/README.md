# Reservoir Lab benchmarks: exact answers, scored in public

**KAI-GeoEnergy · KAI Reservoir Lab** · [Interactive page](https://www.kaiwaterenergy.com/case-reslab-benchmarks) ·
[On the KAI platform](https://app.kaiwaterenergy.com/demo/reference/reslab-benchmarks) · [Utah FORGE case](../usa-utah-forge-geothermal/)

**Question.** Does the KAI Reservoir Lab solver give the right answer where the right answer is known?

The KAI engine (private) runs every benchmark with `kai-engine reference reslab-benchmarks` and writes one file,
[`results/reslab_benchmarks.json`](results/reslab_benchmarks.json) (schema `kai.benchmarks/1`). Each benchmark carries
its **pass rule, set before running**, its result, pass or fail, and the curves to plot. The command fails if any rule
fails. Since phase 8 the file also carries the **two-phase group** (high-temperature geothermal, In build), shown with
its failures in [`../geothermal-two-phase`](../geothermal-two-phase/); the nine benchmarks below must still all pass.

[`01_benchmarks.ipynb`](01_benchmarks.ipynb) does not trust the file. It recomputes each exact answer with its own short
code ([`bench_tools.py`](bench_tools.py), NumPy and SciPy only), checks every published number against the
recomputation (39 numbers), checks that every pass flag follows from its rule, and stops if anything disagrees.

## Results (simulated; run 28 Nov 2026)

| Benchmark | What it checks | Result | Rule (set before running) | |
|---|---|---|---|---|
| Lauwerier (1955) | heat into one aquifer from the rock around it | max \|Δθ\| 0.019; θ = 0.5 time +0.69 % | ≤ 0.03; ±3 % | pass |
| Gringarten, Witherspoon and Ohnishi (1975) | heat from rock blocks between parallel fractures (dual continuum) | max \|Δθ\| 0.0087 / 0.0075; heat balance closes | ≤ 0.03; ±1 % | pass |
| Exact anisotropic doublet | full permeability tensor on a tilted grid | converged breakthrough +0.67 % (diagonal-only −39.5 %, not scored) | ±2 % | pass |
| SPE10 near-well upscaling, layers 36 and 85 | coarse well-pair rate | global −0.11 % / −0.01 %; local +4.4 % / +5.5 % (old methods +18 to +282 %) | ±1 %; ±10 % | pass |
| open-DARTS 2.1.0, 3-D doublet, 20 years | another simulator | breakthrough −0.36 % (4.91 vs 4.92 years); T within 0.03 °C; Δp −0.04 % | ±5 %; 0.5 °C; ±2 % | pass |
| Theis / Thiem / Peaceman | pressure around a pumped well | +0.02 to −0.36 % / +0.76 % / −0.26 % | ±2 % / ±1 % / ±2 % | pass |
| Ramey / Darcy–Weisbach | temperature and pressure along the well | to rounding | 0.1 °C / ±0.1 % | pass |
| Gringarten–Sauty, grid convergence | when the cold front arrives | TVD converged +0.77 %; 20 m upwind 5 % drop at 0.74 × first arrival | ±2 %; 0.6–1.3 × | pass |
| Utah FORGE 58-32 log | the temperature model against field data | RMSE 1.7 °C (440–2,290 m) | ≤ 3 °C | pass |

Six of the nine have exact answers. The numbers in this table are rounded from the results file; the notebook asserts
the file.

**Where it still fails.** The phase 5 coarse-model *front correction* failed its pre-set rule (median error ≤ 15 % and
P10, P90 within ±30 % at 10 and 40 kg/s): at 10 kg/s the corrected breakthrough is 20 % early. So coarse models publish
30-year heat, not breakthrough times. It is carried in the file as a known failure (not rerun; the verdict is read from
[`kai_engine_phase5.json`](../usa-utah-forge-geothermal/results/kai_engine_phase5.json), whose SHA-256 the file records).

**Numerical dispersion, stated.** On 20 m cells a first-order model brings the 5 % drop early (0.74 × the first
arrival). That is why KAI publishes breakthrough times as grid-converged values with their error (GCI).

## Data and licences

* **Utah FORGE** (GDR 1205 model, GDR 1101 58-32 log): CC BY 4.0, U.S. Department of Energy, via the Geothermal Data
  Repository. The engine fetches the files and checks their SHA-256 ([DATA.md](DATA.md)); the notebook also compares the
  log in the results file with the FORGE case's own copy ([`../usa-utah-forge-geothermal/data/`](../usa-utah-forge-geothermal/data/)).
* **SPE10 model 2** (Christie and Blunt, 2001): free to download from the SPE Comparative Solution Project, but **no
  open licence is stated**. So nothing from it is in this repository: the engine fetches it at run time (pinned SHA-256)
  and the results file holds error numbers only.
* **open-DARTS 2.1.0**: its PyPI binaries are GPL-3.0; the engine runs it as a separate process in its own environment.
* Licence of this folder: [LICENCE.md](LICENCE.md).

## Run it

```bash
pip install -r ../requirements.txt
jupyter lab 01_benchmarks.ipynb          # or: python make_notebook.py, then execute
```

The notebook needs no engine and no download: under a minute on a laptop. The benchmarks themselves take about ten
minutes in the engine (most of it the grid-convergence runs).

All KAI results are **simulated**. The benchmarks are the authors' published problems; the results are KAI's.
