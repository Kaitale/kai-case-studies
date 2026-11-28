# Data

| File | What | SHA-256 |
|---|---|---|
| `results/tp_benchmarks.json` | the two-phase group of `kai-engine reference reslab-benchmarks` (schema kai.benchmarks/1) | `9c18dd234164a67dea352d75b83b7c646025f06d1b1145a7360b90447e4f06bd` |
| `results/tp_synthetic.json` | KAI engine output, `kai-engine reference tp-synthetic` (schema kai.reslab.tpresult/1), synthetic field | `3b11b15712124bec38684c8cd0b38de6f617955a422768adb9a81c1d463cc8d6` |
| `results/published_numbers.json` | the numbers the README and the website quote, from the files above | `7593e00718bd4a9f4f02c213b4dcfa2332fa2e292ea80cd75bed8acba3249084` |

No external data files: the field is made up by KAI. The benchmark inputs are fetched by the engine at run time from
github.com/waiwera/waiwera (commit 3535153, LGPL-3.0). See [LICENCE.md](LICENCE.md).
