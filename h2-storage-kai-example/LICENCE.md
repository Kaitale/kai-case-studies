# Licence and credits

| What | Licence |
|---|---|
| Code (`make_notebook.py`, the notebook's code cells) | MIT, © 2026 KAI Water & Energy (see the repository's `LICENSE`) |
| Result files (`results/`), figures, text | CC BY 4.0, © 2026 KAI Water & Energy. The results are simulated by the KAI engine's hydrogen storage screening model (not open source) on a synthetic store made up by KAI |

CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

## Sources

No measured data are used: the store is synthetic. Quoted in the model and in this case:

* Hogeweg, S., Strobel, G. and Hagemann, B. (2022). Benchmark study for the simulation of Underground Hydrogen Storage
  operations. *Computational Geosciences* 26, 1367–1378. https://doi.org/10.1007/s10596-022-10163-5. Open access,
  CC BY 4.0. Used for: the benchmark's targets (Table 5) and the hydrogen solubility the model's dissolution uses.
  Its input data are not used in this example; KAI's benchmark run uses them (TU Clausthal's copy, CC BY, by the owner's
  decision of 29 Nov 2026): see [h2-storage-benchmark-hogeweg](../h2-storage-benchmark-hogeweg/).
* Gas properties: CoolProp (MIT), implementing Leachman et al. (2009) for H₂, Span et al. (2000) for N₂, Setzmann and
  Wagner (1991) for CH₄, Span and Wagner (1996) for CO₂ and Beckmüller et al. (2021) for hydrogen mixtures.

No partnership or endorsement by any of these authors is implied.
