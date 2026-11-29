# Underground hydrogen storage: a worked example (synthetic store)

**KAI-GeoEnergy · screening, not bankable engineering · hydrogen storage is a Preview (its published benchmark passed, 29 Nov 2026).**

*How much hydrogen can we cycle through this site, how much cushion gas, what recovery and purity per cycle, and what
are the losses, with P10–P90?* This case answers it for a **synthetic domed sandstone store made up by KAI** (not a real
place): crest 1,100 m, 25 m thick, 80 m of closure over
2.5 km, 150 mD, 2 wells, 250 million Sm³ of
N2 cushion gas, 5 cycles of 120 days of injection and 120 days of withdrawal.

| Notebook | Key result |
|---|---|
| [1 · Hydrogen storage, worked example](01_h2_storage.ipynb) | Over 20 members the store gives back **37 %** of the hydrogen injected in the first cycle and **74 %** (P10–P90 70–75 %) in cycle 5; the gas withdrawn is **84.7 %** then **97.2 %** hydrogen; about **251 GWh** of hydrogen comes back in the last cycle. Base case by cushion gas, last-cycle recovery: N2 74 %; CH4 75 %; CO2 76 %. *Simulated, screening* |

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

## The published benchmark: passed (benchmark status: passed)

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
