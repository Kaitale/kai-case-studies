# Utah FORGE decision chart: widening the trained range to 75 m and 800 m — the rule

Written and committed on 29 Nov 2026 **before any of these runs**. It is not changed after a result is seen.
The same text is committed in the engine repository, where the run module mirrors it and a test fails if the two drift.

## What "trained range" means

The decision chart (case part 7) is a surrogate: a Gaussian-process model trained on 100 runs of a proxy doublet whose
spacing spans 75–800 m. Phase 6 checked it against full proxy runs (8 members each) at three points: 100 m at 10 kg/s,
400 m at 40 kg/s and 600 m at 80 kg/s. Since phase 7 D the page draws only 100–600 m solid and labels the rest
"extrapolated". Those three checks had no pass rule: they were reported (surrogate P50 minus full-run P50: +2.3, +10.4
and +6.0 °C). They stay as they are.

## The new checks

Full proxy runs at **75 m (5 and 10 kg/s)** and **800 m (20 and 80 kg/s)**: 8 members each, the same member sample and
seeds as the phase 6 checks, the phase 6 proxy (starting temperature 207.06 °C) and the phase 6 slab distribution. The
surrogate is the phase 6 one, rebuilt from the published phase 6 results by the same code.

## Validity (or the result is "not determined" and the page does not change)

* **D-V1. The published chart is reproduced.** Every cell of the rebuilt chart is within **0.05 °C** of the published
  30-year temperature P50, and the three published checks are reproduced within **0.05 °C** (full-run P50 and surrogate
  P50).

## Pass rule, per end of the range

An end (75 m, or 800 m) joins the trained range only if, at **both** of its check rates:

* |surrogate P50 − full-run P50| ≤ **9.7 °C** (the surrogate's published held-out error, the ± shown beside the chart;
  the stored value, 9.71 °C, is the limit used), and
* no member fell back to the baseline model, and
* at least **6 of 8** full runs finished.

The two ends are scored separately. An end that fails stays greyed and labelled "extrapolated", with its numbers shown.

## What a pass does not show

These checks test the surrogate against the proxy it was trained on. They do not test the assumption written under the
chart: that stimulation at another spacing makes a connected network like today's 16A/16B one. FORGE's data show that
network at one spacing only. That sentence stays on the page whatever the result.

Stated openly: the phase 6 check at 400 m and 40 kg/s (+10.4 °C) would not meet this rule's 9.7 °C. It had no rule
when it ran, so it is not rescored and the 100–600 m range is not narrowed here; it is listed for the owner.

The chart stays tied to the published phase 6 30-year temperature at 10 kg/s. The dual-continuum value is 0.5 °C lower
(known from phase 7 D); the chart is not re-tied in this step.
