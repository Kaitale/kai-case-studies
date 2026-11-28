# Utah FORGE well tests: published interpretations to compare with

Every number a KAI analysis of `data/` will be compared with, each with its exact source and a short verbatim quote.
Quotes are copied from the downloaded files (SHA-256 in DATA.md) unless marked "web reader". Units are as published;
conversions are added in brackets only where marked. A value that could not be checked is marked **not verified**.
Depths in the 16B report are feet from the drill-floor/Kelly-bushing datum unless stated (GDR 1570 Readme: "The correct
ground level datum is 5415.65 ft, with the elevation of the drill floor and Kelly bushing (reference datum) at 5442.65
ft."); the 16B gradients are pressure divided by station TVD (e.g. 4536 / 5655.2 = 0.802).

## 1. Well 16A(78)-32, stage 1 (16–17 April 2022)

### 1a. Service company's stage summary (surface values)

Source: GDR 1379, `16A78-32_Stimulation_Stage 1.zip` → `Stage 1/Email_Stage_1_As Pumped.docx` (StrataGen e-mail of
17 Apr 2022, "University of Utah - 16A (78)-32 - Stage 1 of 3 Summary"), tables in the e-mail body.

| Quantity | Value | Verbatim |
|---|---|---|
| Static wellhead pressure before stage 1 | 2,358 psi (surface) | "Observed static wellhead pressure prior to the treatment was 2,358 psi." |
| ISIP | 4,019 psi (surface) | "Final ISIP \| 4,019 psi" |
| Fracture gradient | 0.905 psi/ft | "Final FG \| 0.905 psi/ft" (the depth used is not stated; **not verified**) |
| 5-, 10-, 15-min shut-in pressures | 3,715 / 3,582 / 3,501 psi (surface) | "5-minute \| 3,715 psi", "10-minute \| 3,582 psi", "15-minute \| 3,501 psi" |
| Pumping time | 08:58 PM to 11:16 PM | "Start Time: 08:58 PM", "End Time: 11:16 PM", "Pump Time: 2:18" |
| Volume | 4,261 bbl clean | "Clean Fluid Volume \| 4,261 bbls" |
| Rate and pressure range | 4.9–54.8 bpm; 3,567–6,135 psi | "Minimum \| 4.9 \| 3,567", "Maximum \| 54.8 \| 6,135" |

### 1b. End-of-job report (interval and shut-in)

Source: GDR 1379, `16A(78)-32_Stimulation_EOJ Report April 2022 Frac'ing.zip` → `EOJ Report May 19 2022.docx`
(England and McLennan, May 2022, as cited by GDR 1408).

| Quantity | Value | Verbatim |
|---|---|---|
| Casing shoe (top of the open hole) | 10,787 ft MD | "into the open-hole section below the 7-inch casing shoe at 10,787 ft MD" |
| Check-shot perforation | 10,826–10,828 ft MD | "positioned to perforate at 10,826 – 10,828 ft MD" |
| Stage 1 interval length | 200 ft open hole | "This stage was pumped into the 200 ft long open-hole section of the well." |
| Shut-in | 4 h | "4,261 bbl were pumped after which the well was shut in for four hours before being flowed back." |
| Earlier shear stimulation test (same day) | no ISIP | "Upon shutdown, there was no definitive ISIP that could be determined as there was essentially no pressure drop." |

### 1c. Colorado School of Mines falloff analysis

Source: GDR 1408, `CSM FORGE 16A(78)-32 Stage 1 - Pressure falloff Analysis_8.04.2022 (1).pdf` (15 slides). The
analysis uses a **bottom-hole** treating pressure (slide 6, "Bottomhole Treating Pressure (psi)"); how it was obtained
from the surface record is not stated (**not verified**).

| Quantity | Value | Slide | Verbatim |
|---|---|---|---|
| Closure | none observed | 2 (and GDR page) | "after using the classic G-function plot, no closure stress was observed" |
| Interval | 10,826–10,828 ft MD, ~8,512 ft TVD, 68° | 4 | "Open Hole Section 10,826-10,828 ft MD 68o to the vertical ∼ 8512 ft TVD ∼ 4327 BBL" |
| Step-down rates used (Table 1) | q1 49.85 … q6 4.91 bbl/min at 78.47 … 106.04 min | 9 | "q6 106.04 4.91 1.77 7070.4" (Table 1, time min, bbl/min, h, bbl/day) |
| Effective fracture permeability | 0.492 mD | 11 | "k_f,eff = 0.492 mD" (linear-flow superposition; inputs below) |
| Inputs to k | T 358 °F (181 °C), q 7070.4 RB/D, μ 0.152 cP, h 656 ft (200 m), L_f 328 ft (100 m), φ 0.0118, c_t 6 × 10⁻⁶ psi⁻¹, slope m 278.95 psi/hr^½ | 11 | table "Parameter / Unit / Value" |
| kh | not published; 0.492 mD × 656 ft = 323 mD·ft (**derived here**, not a published number) | | |
| Extrapolated reservoir pressure | 5,264 psi (bottom hole) | 12 | "p_R = 5264 psi"; fit "y = 278.95x + 5263.8" |
| Bottom-hole ISIP | 7,818 psi | 12 | "ISIBHP = 7818 psi" |
| Pressure at Δt = 0 from the line | 7,538 psi | 12 | "p_wf = 7538 psi" |
| Skin pressure drop | 280 psi | 12 | "Δp_skin = 7818 − 7538 = 280 psi" |
| Fracture-face skin | 0.596 | 13 | "S_hf^face = −280 · 0.492 · 656 / (141.2 · 7070.4 · 0.152) = 0.596" (the slide's numerator carries a minus sign but the result is positive, as printed) |

Notes: the slide-4 depth "10,826-10,828 ft MD" is the perforation, not the whole 200-ft interval. The 0.905 psi/ft
gradient (1a) and the CSM 7,818 psi bottom-hole ISIP use different, unstated hydrostatic corrections; neither depth
basis is verified.

## 2. Well 16B(78)-32 minifracs (28 June – 2 July 2023)

Source: GDR 1596, `Battelle-2-2439-AF1_Milestone 3.4 (In-Situ Stress Measurement) Report.pdf`. Page = printed page
(PDF page in brackets). Pressures are downhole interval pressures in psi; gradients psi/ft over station TVD.

### 2a. Headline values

| Quantity | Value | Page | Verbatim |
|---|---|---|---|
| Best Shmin (unadjusted) | 0.6 psi/ft (MF-2 ISIP) | i (2) | "The ISIP from minifrac test MF-2 (0.6 psi/ft) is considered to be the most representative value of Shmin magnitude." |
| Cooling adjustment | up to 0.34 psi/ft, mid 0.2 psi/ft | i (2) | "was estimated to be as large as 0.34 psi/ft with a “mid-range” value of 0.2 psi/ft" |
| Adjusted Shmin range | 0.6 / 0.8 / 0.94 psi/ft | ii (3) | "estimate ranges from 0.6 psi/ft (no adjustment) to 0.94 psi/ft (high adjustment), with a middle value of 0.8 psi/ft." |
| Vertical stress | ~1.08 psi/ft | i (2) | "Vs was estimated to be ~1.08 psi/ft across the depth interval where the seven minifrac tests were conducted." |
| Pore pressure (assumed, for the stress profiles) | 0.4 psi/ft | 5-1 (84) | "Pp = Pore pressure (0.4 psi/ft)" |
| Breakdown seen | MF-2, MF-4, MF-5 only | i (2) | "breakdown was observed in only three tests (MF-2, MF-4, and MF-5)" |
| MF-2 closure range | 0.56–0.6 psi/ft | 3-35 (55) | "Estimated closure pressure for MF-2, considering all methods of analysis and all test cycles, range from 0.56 psi/ft to 0.6 psi/ft." |
| MF-4 most reliable | 0.56–0.60 psi/ft | 3-35 (55) | "the ISIP and the FCP determined from the bi-linear method (0.56 to 0.60 psi/ft) are considered to be the most reliable estimates of FCP for MF-4." |
| Permeability / kh | not reported | | |

### 2b. Per test and cycle (Tables 3-1 to 3-7, summarised in Table 3-8, pages 3-36 and 3-37, PDF 56–57)

ISIP = closure pressure picked by the P-inflection (ISIP) method; Bi = bi-linear pressure-decay method. "—" = not
determined ("NA", "ND" or "---" in the report). √ in the report marks re-opening pressures.

| Test / cycle | Station MD; TVD (ft) | Breakdown psi (psi/ft) | Re-opening psi (psi/ft) | Propagation psi (psi/ft) | ISIP psi (psi/ft) | Bi psi (psi/ft) | Source table (page) |
|---|---|---|---|---|---|---|---|
| MF-1/1 | 5657; 5655.2 | — | — | — | 4536 (0.8) | 4526 (0.8) | 3-1 (3-5) |
| MF-1/2 | 5657; 5655.2 | — | 3751 (0.66) | — | 4421 (0.78) | 4423 (0.78) | 3-1 (3-5) |
| MF-2/1 | 5495; 5494 | 3531 (0.64) | — | 3328 (0.61) | 3312 (0.60) | 3288 (0.60) | 3-2 (3-11) |
| MF-2/2 | 5495; 5494 | — | 3194 (0.58) | 3258 (0.59) | 3249 (0.59) | 3237 (0.59) | 3-2 (3-11) |
| MF-2/3 | 5495; 5494 | — | 3116 (0.57) | 3330 (0.61) | 3327 (0.61) | 3323 (0.60) | 3-2 (3-11) |
| MF-3/1 | 5202; 5201.1 | — | — | 2750 (0.53) | 2747 (0.53) | 2745 (0.53) | 3-3 (3-16) |
| MF-3/2 | 5202; 5201.1 | — | 2625 (0.5) | 2898 (0.56) | 2891 (0.56) | 2853 (0.55) | 3-3 (3-16) |
| MF-4/1 | 5980; 5966.18 | 3645 (0.61) | — | 3337 (0.56) | 3328 (0.56) | 3315 (0.56) | 3-4 (3-21) |
| MF-4/2 | 5980; 5966.18 | — | 3475 (0.58) | 3616 (0.61) | 3597 (0.60) | 3568 (0.60) | 3-4 (3-21) |
| MF-4/3 | 5980; 5966.18 | — | 3432 (0.58) | 3619 (0.61) | 3588 (0.60) | 3556 (0.60) | 3-4 (3-21) |
| MF-5/1 | 5919; 5909 | 3915 (0.66) | — | 3265 (0.55) | 3262 (0.55) | 3250 (0.55) | 3-5 (3-25) |
| MF-5/2 | 5919; 5909 | — | 3527 (0.60) | 3610 (0.61) | 3620 (0.61) | — (ND) | 3-5 (3-25) |
| MF-6/1 | 5639; 5637 | — | — | 3481 (0.62) | 3476 (0.62) | 3473 (0.62) | 3-6 (3-29) |
| MF-6/3 | 5639; 5637 | — | 3313 (0.59) | 3426 (0.61) | 3418 (0.61) | 3405 (0.60) | 3-6 (3-29) |
| MF-7/1 | 5616; 5614 | — | — | 3359 (0.60) | 3359 (0.60) | 3346 (0.6) | 3-7 (3-34) |
| MF-7/2 | 5616; 5614 | — | 2933 (0.52) | 3451 (0.61) | 3450 (0.61) | — | 3-7 (3-34) |
| MF-7/3 | 5616; 5614 | — | 2933 (0.52) | 3478 (0.62) | 3475 (0.62) | 3479 (0.62) | 3-7 (3-34) |

Not analysed in the report: MF-3 cycles 3 and 4 ("cycles 3 and 4 of MF-3 were rebound tests"), MF-5 cycle 3 ("cycle 3
of MF-5 was a step-rate test"), MF-5 cycle 4 and MF-6 cycle 2 ("not analyzed because packer lost seal during test").
Table 3-8 also lists SRT, pressure-derivative and G-function closure picks per cycle (e.g. MF-2/1: SRT 3260 (0.59),
P-Der1 3235 (0.59), G1 3270 (0.6), G2 3211 (0.58)); copy them from Table 3-8 if needed (their column alignment in the
PDF text is ambiguous, so they are not transcribed here: **not verified**).

Verbatim row samples (Table 3-1, page 3-5): "MF-1 1 5657 5655.2 NA NA NA NA 4536 0.8 4526 0.8"; (Table 3-2, page
3-11): "MF-2 1 5495 5494 3531 0.64 3328 0.61 3312 0.60 3288 0.60".

Per-cycle rates and volumes (report text, section 3): MF-1 "approximately 5.0 and 5.2 cc/sec", "5.4 L and 4.3 L"; MF-2
"approximately 6.75 cc/sec (0.4 L/min)", "2.95 L, 5.44 L, and 7.77 L"; MF-3 "5.47 cc/sec for cycle 1 and 18 cc/sec for
cycles 2, 3 and 4", "2.68 L, 8.85 L, 9.73 L, and 13.27 L"; MF-4 "5.10 cc/sec for cycle 1, 20 cc/sec for cycle 2, and
26.8 cc/sec for cycle 3", "2.95 L, 11.51 L, and 9.73 L"; MF-5 "5.2 cc/sec for cycle 1, 26 cc/sec for cycle 2, 0.33 to
28.33 cc/sec for cycle 3, and 5.3 cc/sec for cycle 4", "4.02 L, 10.61 L, 8.84 L and 22.44 L"; MF-6 "24 cc/sec for cycle 1
and 33 cc/sec for cycle 3", "11.5 L and 7 L"; MF-7 "36 cc/sec for cycle 1, 34 cc/sec for cycle 2, and 31 cc/sec for
cycle 3", "22.87 L, 28.32 L, and 30 L".

### 2c. Flowback-based closure (Table 6-3, page 6-19, PDF 106)

| Test / cycle | Flowback analysis psi/psi/ft | Fall-off (ISIP) psi/psi/ft | Verbatim |
|---|---|---|---|
| MF-1/1 | 3902/0.69 | 4536/0.8 | "MF-1 Cycle 1 3902/0.69 4536/0.8a" |
| MF-5/1 | 2932/0.5 | 3262/0.55 | "MF-5 Cycle 1 2932/0.5 3262/0.55a" |
| MF-6/1 | 3231/0.57 | 3476/0.62 | "MF-6 Cycle 1 3231/0.57 ... 3476/0.62a" |

## 3. Well 58-32 (MU-ESW1), open hole, September 2017 (and 2019)

### 3a. Moore et al. (2020), Stanford workshop paper

Source: GDR 1146, `Moore_UtahFORGE_overview_Stanford_2020.pdf`.

| Quantity | Value | Page | Verbatim |
|---|---|---|---|
| Open-hole interval | 45 m (147 ft) below the 9-5/8-in shoe | 5 | "to determine stress magnitudes and permeability in the 45 m (147 ft) of open hole below the 9 5/8-inch casing shoe" |
| 2017 test dates | 22–23 Sep 2017 | 5 | "a Diagnostic Fracture Injection Test (DFIT) at ~1431 L/min (~9 bpm) with an extended shut-in on September 22, 2017" |
| Shmin gradient, 2017 open hole | 14.7–17.6 kPa/m (0.65–0.78 psi/ft) | 8 | "stress gradients, based on the stimulation of the open hole section ranged from 14.7 to 17.6 kPa/m (0.65 to 0.78 psi/ft) for the 2017 test" |
| Shmin gradient, 2019 open hole (best) | 16.7–17.6 kPa/m (0.74–0.78 psi/ft) | 8 | "16.7 to 17.6 kPa/m (0.74-0.78 psi/ft) for the 2019 test. The 2019 gradients are interpreted to provide the best estimates of hmin." |
| Sv gradient | 25.6 kPa/m (1.13 psi/ft) | 1 | "A gradient of 25.6 kPa/m (1.13psi/ft) was calculated for V." |
| Matrix permeability | < 30 µD | 1 | "measured permeabilities are low, less than 30 micro-darcies" |
| 2019 zone 1 (7368–7515 ft GL) closure, cycle 4 | 5802 / 5450 / 5200 psi; 0.77–0.78 / 0.73 / 0.7 psi/ft | 7 (Table 1) | row "1 4 3955 5 30 2947 5802 5450 5200 0.73 0.7 Shut-in 18.79", with "7368-"/"7515" and "0.77-"/"0.78" on the lines above and below in the PDF text (columns: max tubing pressure psig, rate bpm, volume bbl, shut-in tubing pressure psig, closure stress psi, gradient psi/ft) |
| 2019 zone 1, cycle 7 (best SRT, friction-corrected) | 5250 psi; 0.7 psi/ft | 7 (Table 1) | "5250 0.7 Shut-in 5 ... These are the best SRT extrapolations because the data are friction-corrected" |

Table 1 is for the 2019 program; the column alignment of the PDF text is partly ambiguous (several closure values per
cycle), so use the table rows above with care.

### 3b. Stress logging spreadsheet

Source: GDR 1032, `58-32 stress logging data.xlsx`, sheet `MU-ESW1_`, cells O2:Q8. These are the points plotted as
"Measured - Minimum", "Measured - Maximum" and "Pore Pressure" on the workbook's charts (series names from the chart XML;
axis "Logging Depth (ft MD KB)"). The cells hold formulas, so the gradients are the authors' inputs:

| Quantity | Value | Cell formula (verbatim) | Depth |
|---|---|---|---|
| Measured Shmin, low | 0.58 psi/ft × 7419 ft = 4303 psi | `=0.58*7419` (O5) | plotted at 7427 ft MD KB (P5) |
| Measured Shmin, high | 0.63 psi/ft × 7419 ft = 4674 psi | `=0.63*7419` (O6) | 7427 ft MD KB (P6) |
| Measured SHmax, low / high | 0.68 and 0.82 psi/ft × 7419 ft | `=0.68*7419` (Q5), `=0.82*7419` (Q6) | 7427 ft MD KB |
| Pore pressure | 3200 psi at 7427 ft (0.431 psi/ft) | `=3200/7427*P2` (O2) | line from 6975 to 7497 ft MD |

Which test produced the 0.58–0.63 psi/ft is not stated in the workbook (GDR page: "Measured stress data were used to
correct logging predictions of in situ stress"); 7419 ft is presumably TVD (**not verified**).

### 3c. Xing, McLennan and Moore (2020), *Energies* 13, 5842 (web reader; not downloaded)

Read through a web reader at https://mdpi.com/1996-1073/13/21/5842; the quotes and numbers below are as returned by the
reader and are **not verified against the PDF**.

* Interval: "extending from the production shoe at 2248 m MD to the plug back total depth at 2294 m MD"; gradients:
  "all gradient calculations were carried out at a depth of 2262 m true vertical depth (TVD), relative to the RKB".
* Summary: "The closure stress gradients are: 15.2–18.3 MPa/km in Zone 1 2017, 16.7–18.8 MPa/km in Zone 1 2019,".
* Table A1, "Summary of the stress measurement results of Zone 1, 2017 (true vertical depth (TVD) is 2262 m)."
  (bottom-hole stress magnitudes):

  | Cycle (comment; rate m³/s; volume m³) | Method | Magnitude MPa | Gradient MPa/km |
  |---|---|---|---|
  | C1 (Packer Leak; 0.001; N/A) | — | — | — |
  | C2 (Micro HF; 0.001; 0.4) | 2a RO / 2b ISIP | 34.5 / 35.4 | 15.2 / 15.6 |
  | C3 (Micro HF; 0.001; 0.7) | 3a RO / 3b ISIP | 35.4 / 36.4 | 15.6 / 16.1 |
  | C4 (Micro HF; 0.002; 1.6) | 4a G / 4b RO / 4c ISIP | 35.2 / 37.5 / 38.3 | 15.6 / 16.5 / 17.0 |
  | C5 (DFIT; 0.023; 10.7) | 5a G / 5b RO | 37.9 / 41.2 | 16.7 / 18.3 |
  | C6 (Fracture not Opened; 0.001; 0.6) | — | — | — |
  | C7 (Step rate test; 0.016; 12.2) | 7a SRU / 7b G / 7c RO | 37.8 / 39.7 / 40.6 | 16.7 / 17.6 / 17.9 |
  | C8 (DFIT Proppant; 0.017; 13.8) | 8a G / 8b RO | 39.1 / 41.3 | 17.2 / 18.3 |

* Pore pressure, permeability, kh: not reported (per the web reader).
* Whether the 2017 pressures in the paper are from a downhole gauge (as GDR 1109 appears to be) or surface pressure plus
  hydrostatic: **not verified**.

## Summary of the comparison targets

| Well / test | Closure or Shmin to compare | Depth | Source |
|---|---|---|---|
| 16A(78)-32 stage 1 | no closure on the G-function; surface ISIP 4,019 psi; BH ISIP 7,818 psi; p* 5,264 psi; k_f,eff 0.492 mD | ~8,512 ft TVD, open hole from 10,787 ft MD | GDR 1379 e-mail; GDR 1408 slides 2, 11, 12 |
| 16B(78)-32 MF-1…MF-7 | per-cycle ISIP 2,747–4,536 psi (0.53–0.80 psi/ft); best 0.6 psi/ft (MF-2) | 5,201–5,966 ft TVD | GDR 1596 Tables 3-1 to 3-8 |
| 58-32 2017 open hole | 34.5–41.3 MPa (15.2–18.3 MPa/km) by cycle; 0.65–0.78 psi/ft (Moore et al.); 0.58–0.63 psi/ft plotted in GDR 1032 | 2262 m TVD (Xing et al.); 7419–7427 ft (GDR 1032) | Xing et al. 2020 (web reader); GDR 1146 p. 8; GDR 1032 |
