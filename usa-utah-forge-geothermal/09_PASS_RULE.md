# Utah FORGE forecasts on the dual-continuum heat model: definitions and pass rule

Written and committed on 29 Nov 2026 **before any run of this step**. It is not changed after a result is seen.
The same text is committed in the engine repository, where the run module mirrors it and a test fails if the two drift.

## Why this step

Phase 7 D1 (run `forge-phase7d-2026-11-29-e798edd569`, rule [08_PASS_RULE.md](08_PASS_RULE.md), notebook 8) failed: with heat
conducting out of the rock blocks (the phase 5 dual continuum, LTNE), the produced water cools 5 % much earlier than the
published phase 6 case says, while the 30-year temperature barely moves. The owner decided on 29 Nov 2026 to move the
published FORGE forecasts to the dual-continuum model. Before that, the breakthrough definition has to be looked at
again, and the rule for the new numbers has to be fixed.

**Phase 6 and phase 7 D results stay shown as they were.** The 7 D verdict stays FAIL under its own rule. Nothing here
rescored it.

## What is already known, and what is not

The 7 D results file already holds, per member, rate and b_t: the produced-water temperature each year, the 30-year
temperature, the 5 % time of the produced water, the heat output in year 1 and after 30 years, and the injector
pressure. This rule was written knowing them. They are restated below with no new threshold.

Not known when this was written (never computed or stored): the **mixed temperature** at the producer, its 5 % time,
and anything under the 16B-minifrac Shmin in the dual-continuum model. Only these are scored blind.

## The breakthrough definition, revisited

In the single-continuum model (phases 3 to 6) each 35 m cell has one temperature: its water and all its rock together.
"Breakthrough" was the time that temperature at the producer had fallen 5 % of (initial − reinjection). In the
dual-continuum model the fracture water and the rock blocks have their own temperatures. The same words then pick the
fracture water alone, which is a different quantity: it reacts to the first cooled water on the fastest path, while
most of the rock at the producer is still hot. That is the early dip. It is real in the model, but it depends on the
spacing of the flowing fractures (uncertain within ×0.5–2) and it is not the same thing phase 6 measured.

From this step on, **two times are published, always together, each under its own name**:

1. **First cooling of the produced water** (`t_water5`). Years until the produced water (mass-weighted over the
   producer's cells, the fracture continuum) has fallen 5 % of (initial − reinjection). This is the definition of
   phases 3 to 7 D, unchanged. **It is what a thermometer at the well would see.**
2. **Thermal breakthrough at the producer** (`t_mixed5`). Years until the **mixed temperature** at the producer has
   fallen 5 % of (initial − reinjection). The mixed temperature of a cell is the heat-capacity-weighted mean of its
   fracture water and all its matrix shells: the one temperature the cell's water and rock would have in equilibrium.
   Cells are weighted by their production rate, as for the produced water. In the single-continuum model the mixed
   temperature is the cell temperature, so **this is the phase 6 definition carried over without change**, and a
   comparison with the published phase 6 breakthrough is like for like.

Limit of the new definition, to be stated wherever it is shown: the mixed temperature is not measured at a well. A
plant feels the water. So the page never shows `t_mixed5` without `t_water5` and the produced-water temperature after
1, 5, 10 and 30 years beside it.

Both use the reinjection temperature 60 °C and each series' own first value, with linear interpolation between steps,
as in the earlier phases. A time not reached in 30 years is reported as "beyond run" and counts as later than
any finite value.

Reported with no threshold, so the owner can choose another definition later without a new run: the 10 % and 25 % times
of both series, and both series at 121 times (0.05 to 30 years).

## The run

Per member of the published ensemble (20 members; phase 4 parameters, phase 6 temperature draw, phase 5 spacing
multiplier), exactly the model of 7 D: dual continuum with 8 MINC shells, b_t = f · b_h, the hydraulic aperture
refitted to the August 2024 pressure difference, Barton–Bandis apertures, 35 m cells, reinjection 60 °C, 30 years.

* The matched f (f_lo, f_mid, f_hi) and the refitted aperture factor of each member are **read from the 7 D results
  file**, not matched again: they are the published tracer match.
* Rates 5, 10 and 20 kg/s under the GDR 1222 recommended Shmin, at f_lo, f_mid and f_hi.
* Also, at f_mid only: 2.5, 5 and 10 kg/s under the 16B minifracs as measured (GDR 1596, 13.57 MPa/km), the case behind
  the published cautious limit. Each Shmin case sets both the limit and the Barton–Bandis normal stress, as in phase 6.

## Validity (all three, or the result is "not determined" and no page changes)

* **V1.** At least 15 of 20 members run.
* **V2. The 7 D run is reproduced.** At each rate and each of f_lo, f_mid, f_hi, the ensemble P50 of the 30-year
  produced-water temperature is within **0.05 °C**, and the P50 of `t_water5` within **1 %**, of run
  `forge-phase7d-2026-11-29-e798edd569`.
* **V3. The new definition equals the old one where it must.** Phase 6 member 0 at 10 kg/s, re-run on the
  single-continuum model: `t_mixed5` = `t_water5` exactly, and within **0.1 %** of the published 1.7908 years; 30-year
  temperature within **0.01 °C** of the published 125.2297 °C.

## Scored statements (blind)

Reference: the published phase 6 case (run `forge-phase6-2026-10-30-30a594b585`, GDR 1222, 20 members, P50).

| Rate | Start | 30-year temperature | Breakthrough | Heat, year 1 | Heat, after 30 years |
|---|---|---|---|---|---|
| 5 kg/s | 206.78 °C | 149.81 °C | 3.635 years | 3.116 MWth | 1.884 MWth |
| 10 kg/s | 206.78 °C | 126.52 °C | 1.774 years | 6.154 MWth | 2.783 MWth |
| 20 kg/s | 206.79 °C | 104.69 °C | 0.888 years | 11.698 MWth | 3.731 MWth |

* **S1. The transport aperture does not matter for the mixed breakthrough.** At each rate, the P50 of `t_mixed5` at
  f_lo and at f_hi is within **5 %** of the P50 at f_mid. (7 D already showed this for the produced water: 0.02 °C and
  1 %.) *Pass:* the published numbers are those at f_mid. *Fail:* the published P50 is still f_mid, and every published
  P10–P90 is widened to the lowest P10 and the highest P90 of the three.
* **S2. The published breakthrough stands, like for like.** At each of the three rates (f_mid), `t_mixed5` P50 is
  within **15 %** of the published phase 6 breakthrough (the 7 D threshold, unchanged). *Pass:* the page says the
  thermal front reaches the producer about when phase 6 said, and that the water starts cooling earlier. *Fail:* the
  page says breakthrough moved under the like-for-like definition too, with the size and direction. Either way the
  new numbers replace the old ones as the published forecast, and the old ones stay shown beside them.

Overall wording: "breakthrough stands like for like" only if S2 passes at all three rates; otherwise "breakthrough
moved". There is no third wording.

## Restated, no new threshold (known from the 7 D file)

* 30-year produced-water temperature: 7 D gave −1.0, −0.5 and +2.5 °C against phase 6, inside its 3 °C rule.
* Heat after 30 years, heat in year 1, the produced-water temperature after 1, 5 and 10 years, each with its change
  from phase 6. Heat in year 1 is lower because the water has already cooled by then.
* Injector pressure and the highest rate below Shmin for 30 years. The 7 D file already gives all 20 members below the
  GDR 1222 Shmin at 10 kg/s (phase 6: 7 of 20) and none at 20 kg/s. The reason is stated with the number: the
  aperture is refitted to the same August pressure in a model whose fracture water near the injector is already cold
  in the test, so the fitted apertures are wider. This changes a published sentence ("only about 10 kg/s is
  pressure-feasible") and is reported as a change, with the caution that the fit is to one 30-day test.
* Under the 16B minifracs as measured (not in the 7 D file; no threshold set): feasible members at 2.5, 5 and 10 kg/s
  and the highest feasible rate, against the published 4.9 (3.6–6.1) kg/s.

## What is published

P50 with P10–P90, at f_mid (widened if S1 fails), for 5, 10 and 20 kg/s: start temperature; produced-water temperature
after 1, 5, 10 and 30 years; heat in year 1 and after 30 years; `t_water5`; `t_mixed5`; feasible members and the
highest feasible rate. Each with its change from the published phase 6 number. Everything is simulated (KAI engine
TPFA solver, dual continuum). Members that fail to run are reported as failed and left out of the percentiles.

## Decision chart (optional step 3)

Not part of this rule. If full-run checks at 75 m and 800 m are run, their rule is committed in its own file first.
