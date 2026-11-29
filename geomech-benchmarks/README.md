# KAI-GeoEnergy geomechanics benchmarks

Does KAI's coupled geomechanics (one-way thermo-hydro-mechanical coupling, linear poro- and thermo-elasticity, run in
OpenGeoSys 6) give the right answer where the answer is known? And how do its induced-seismicity screening estimates
compare with what Utah FORGE recorded?

- **7 of 7** benchmarks inside pass rules set before any run: Terzaghi consolidation, Mandel's problem (the
  Mandel–Cryer rise), Geertsma (1973) subsidence, the cooled cylinder (Timoshenko and Goodier), the stress change on a
  fault outside a depleting reservoir (Segall-type), zero coupling equal to the frictional Fault Stability Screener, and
  the McGarr (2014) bound on the paper's 18 cases (two of them, Denver and Prague, sit 0.02–0.03 magnitude units above
  the bound with the table's numbers, as McGarr's "somewhat uncertain" bound allows).
- **Utah FORGE (a comparison, not a validation):** the McGarr bound held for the 2022 and 2024 stimulations by about
  2.6 and 1.9 magnitude units. A seismogenic index fitted on 2022 predicted 233 events at or above the 2024 completeness
  magnitude against 917 recorded: **outside the factor of 3 set before running**, shown as it is.

**Follow-ups (29 Nov 2026; rules set before running, in the engine's `rules.py`):**
- **9 of 9** benchmarks now pass. Two were added: the caprock check with SHmax and Shmin kept apart, against a hand
  calculation (the notebook redoes it by eigenvalues), and a first stress–permeability step (a fixed-stress loop in
  1-D against the exact Kirchhoff answer). Two-way coupling stays "not modelled": one step is not the coupled run.
- **The site's own early stage, within the 2022 campaign: fails.** Σ and b fitted on stage 1 predict stages 2–3 at
  0.42 × the recorded count (inside the factor of 3); fitted on stages 1–2 they predict stage 3 at 0.15 × (outside).
  Both had to hold. Event counts stay rough estimates; a coupled run says which Σ it used.

**Earthquake magnitudes are bounds and estimates, not predictions. Screening, not bankable engineering.**

Notebook: [01_geomech_benchmarks.ipynb](01_geomech_benchmarks.ipynb) recomputes the exact answers with `gm_tools.py`
(NumPy, SciPy), checks every pass flag against its rule and re-derives the FORGE numbers from the catalogues (fetched
at run time, SHA-256 checked). Results file: `results/geomech_benchmarks.json` (SHA-256 `a4112e3e56c7a9d69e154e47434bf79f0efe2db520e3bb600c4d009d0a6b0dc3`), written by the KAI
engine (not open source). No partnership with Utah FORGE, DOE, the OpenGeoSys Community or any author is implied.
