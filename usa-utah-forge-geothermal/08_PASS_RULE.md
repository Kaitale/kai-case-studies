# Phase 7 D1 — tracer versus heat at Utah FORGE: the pass rule

Written and committed on 28 Nov 2026 **before any D1 run**. It is not changed after a result is seen.

## The claim under test

The FORGE case (notebook 4, the case page, the guide) says the model returns 5 % of a tracer in about 0.19 h
(0.13–0.44 h) against about 10 h observed, and that this misfit "barely changes the heat results".

## Observed tracer time (the target)

QuantumPro FloTrac nanoparticle tracers of the August 2024 extended circulation test, injected into 16A(78)-32 and
sampled at 16B(78)-32: GDR submission 1701 (Guo, Oliver and Shokanov, 2024), DOI 10.15121/2507443, CC BY 4.0, file
`Qpro_tracers.zip` (SHA-256 4fae4970…caa53b, pinned in `forge_phase4.FILES4`). Report Table 7: from tracer 4 onward
every tracer was first detected within 10.5 h. Tracer 4 is the only one with a clean sample after injection before its
first positive one: last clean 4.5 h, first positive 10.5 h. The report gives no injected tracer mass for the
circulation test, so a measured 5 % recovery time cannot be computed; the target is the first-detection bracket
**[4.5, 10.5] h** after injection.

## What is changed in the model

Per member of the published phase 6 ensemble (20 members, same parameters, same temperature-correction draw,
GDR 1222 recommended Shmin, Barton–Bandis apertures, 35 m cells, reinjection 60 °C):

* **Hydraulic aperture b_h** stays the one that matches the August 2024 pressure difference (cubic law: permeability
  from b_h). It is refitted in each new model exactly as in phase 5/6 (`calibrate4`), so the pressure match holds.
* **Transport/storage aperture b_t = f · b_h**: the fracture porosity that the tracer and the fracture water move
  through is f · φ_h (φ_h = φ_nat + λ φ_stim, the pressure-fitted fracture porosity). Permeability does not change.
* **Matrix diffusion of heat**: the dual-continuum (MINC, 8 shells, LTNE) model of phase 5 (`geoenergy.ltne`), the
  fracture spacing of the member's phase 5 spacing multiplier (1/P32 of the stimulated DFN). The fracture continuum
  holds f · φ_h; the rest of the cell is matrix.
* **Tracer**: conservative, steady August flow, mobile porosity f · φ_h; no matrix diffusion of the tracer (the
  nanoparticles do not enter the granite pores; stated, not tested).

**Matched range** per member: t5(f) = 5 % cumulative recovery of a 30-minute pulse. f_lo gives t5 = 4.5 h, f_hi gives
t5 = 10.5 h, f_mid = √(f_lo · f_hi). The heat runs use f_lo, f_mid and f_hi of each member.

## Pass rule

Reference: the published case, phase 6 (run `forge-phase6-2026-10-30-30a594b585`), GDR 1222, 20 members, P50:

| Rate | 30-year produced temperature P50 | Breakthrough P50 (5 % drop of initial − reinjection temperature) |
|---|---|---|
| 5 kg/s | 149.81 °C | 3.635 years |
| 10 kg/s | 126.52 °C | 1.774 years |
| 20 kg/s | 104.69 °C | 0.888 years |

"**Heat results are robust**" only if, at **each** of the three rates and at **each** of f_lo, f_mid and f_hi
(ensemble P50 over the members at that end of their matched range):

* |T30 P50 (new) − T30 P50 (published)| ≤ **3 °C**, and
* |breakthrough P50 (new) − breakthrough P50 (published)| / breakthrough P50 (published) ≤ **15 %**.

Otherwise the verdict is **fail**: the case page and the FAQ say so with the new numbers, and the sentence "this
barely changes the heat results" is removed.

Reported beside the verdict, not scored: the same dual-continuum model with f = 1 (b_t = b_h), which separates the
effect of the matrix-diffusion model from the effect of b_t; the P10–P90 of every number; the f at which the
model's first arrival (5 % of peak concentration) reaches 10.5 h.

Members that fail to run are reported as failed and left out of the percentiles; if fewer than 15 of 20 run, the
verdict is "not determined".

**Correction, 28 Nov 2026, before any run:** the first version said reinjection 50 °C; the published case
reinjects at 60 °C and defines breakthrough as a 5 % drop of (initial − reinjection) temperature. The wording is
fixed; the thresholds and reference numbers are unchanged.
