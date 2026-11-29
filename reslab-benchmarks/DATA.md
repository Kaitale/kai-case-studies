# Data: sources and checksums

This folder holds **no input data**. The results file is the KAI engine's output; the inputs are fetched by the engine
at run time and checked against these SHA-256 values (pinned in kai-engine, 30 Oct 2026).

| Input | Fetched from | SHA-256 | In this repository |
|---|---|---|---|
| `Mesh Files.zip` (GDR 1205) | https://gdr.openei.org/files/1205/Mesh%20Files.zip | `ee4b35dffcceb4916d44bc3ac8882e715f154a0f9603d524940aee74a7534704` | no (derived values in the FORGE case) |
| `Initial Conditions.zip` (GDR 1205) | https://gdr.openei.org/files/1205/Initial%20Conditions.zip | `fc29649f321cff916849032c27c949e383709caeddae75b0a501c8334bbf826b` | no |
| `58-32_Temp_Pres_11_08_18.zip` (GDR 1101) | https://gdr.openei.org/files/1101/58-32_Temp_Pres_11_08_18.zip | `04de1f0aebe92e6b3963fcc43f054033d0898cab3d9a238f78d8038ec2826ec8` | no (resampled log in the FORGE case `data/`) |
| `Utah FORGE Well and Seismic Locations.csv` (GDR 1358) | https://gdr.openei.org/files/1358/Utah%20FORGE%20Well%20and%20Seismic%20Locations.csv | `7bfc9cf730b8521a71a878ab38381a772ea06821e20f07c06c7ee5e3a5351471` | no |
| `por_perm_case2a.zip` (SPE10 model 2) | https://www.spe.org/web/csp/datasets/por_perm_case2a.zip | `12293c23688069c9600d3498c2ca62c59437daf8dbf4c61efec4a0538cb772e0` | **never** (no stated open licence) |

| Output | SHA-256 |
|---|---|
| `results/reslab_benchmarks.json` (engine commit `eae31d43`, run 2026-11-29T08:43:54Z; the nine Reservoir Lab entries are kept from the run of 2026-11-28, the two-phase group is new) | `18984f1544ed2abb27c40308cfad68095fa99656935cdcd0b8231bf5a5231714` |
| `../usa-utah-forge-geothermal/results/kai_engine_phase5.json` (the known failure's source) | `09416681333e09e48136760a8dacfc09cddc68851ad026cd7c28d48c555085ac` |
