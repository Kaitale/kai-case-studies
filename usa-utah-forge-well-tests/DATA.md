# Utah FORGE well tests: data sources and clean files

Open pressure-time and rate data from three Utah FORGE wells, for a pressure-transient (falloff, DFIT, minifrac) case
study. Everything here was downloaded from the DOE Geothermal Data Repository (GDR, gdr.openei.org) on 28 November 2026.
Each GDR page was read on that day; the licence wording below is what each page shows.

`python -I build_data.py` reads `data/raw/` (checked by SHA-256) and writes the clean CSVs in `data/` and
`data/conversions.json` (units, time origins, every processing choice, per-cycle volumes). `data/raw/` is not committed
(see `.gitignore`); the GDR files are not redistributed.

## Licence as shown on every GDR page used

All seven GDR pages below show the same three things (checked in each page's HTML):

* a status badge: **"Publicly accessible"**;
* a **"License"** link to `https://creativecommons.org/licenses/by/4.0/` with the CC BY icon;
* the site footer: **"Content is available under Creative Commons Attribution 4.0 unless otherwise noted."**

None of the pages notes an exception. Credit line for reuse: *Utah FORGE, U.S. Department of Energy, via the Geothermal
Data Repository (OpenEI), CC BY 4.0*, plus the submission's authors as listed below.

## Sources

### 1. Well 16A(78)-32, stage 1 stimulation, April 2022

| | |
|---|---|
| GDR ID | **1379**, https://gdr.openei.org/submissions/1379 |
| Title | Utah FORGE: Well 16A(78)-32 Stimulation Data (April, 2022) |
| Authors | John McLennan (Energy and Geoscience Institute at the University of Utah) |
| Year | 2022 (data from 18 May 2022; submitted 25 May 2022; last updated 22 Aug 2024) |
| DOI | 10.15121/1871203 |
| Licence | CC BY 4.0, as above |

| File (as downloaded) | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `16A78-32_Stimulation_Stage 1.zip` | 10,606,717 | `6f4e164ddbeb5b2ba2f0d5bf11ae6beac3bddc3ade8d78a516206980d1112eeb` | `Stage 1/University of Utah Forge 16A(78)-32 Stage 1.FPA` (Liberty treatment record, 1 s): `A1: Treating Pressure` (psi), `Slurry Rate` (bpm). `Email_Stage_1_As Pumped.docx`: the service company's ISIP and 5/10/15-min pressures (PUBLISHED.md) |
| `28044193-Pason EDR.csv` (141.49 MB on the page) | 148,358,383 | `da3e4680e3beda88832afbbf5b9dfa49bf28364f1b09e461e446539f0259f50f` | rig EDR, 1 s, 14–24 Apr 2022: `WELLHEAD PSI (PSI (G))` for the shut-in after the Liberty record ends; `FLOW METER (GAL)` to find the start of flowback |
| `Readme_Pason_EDR.docx` | 144,079 | `8fc7bddec78d7aee11056e8bc54a8f6694b5cb9f8a6c905b2fbd6e6cc0b414bd` | column meanings of the Pason file |
| `16A(78)-32_Stimulation_EOJ Report April 2022 Frac'ing.zip` | 29,153,855 | `2e4624533f0b52c380e625513511c65215355d5d7167b01608f254a85a8cc295` | `EOJ Report May 19 2022.docx`: interval, perforation depth and the 4-hour shut-in (text only) |

Not downloaded (not needed): daily reports, low-rate pumping, shear stimulation test, stages 2 and 3, tracers, the
"Standard" Pason copy.

### 2. Well 16A(78)-32, stage 1 falloff analysis (slides)

| | |
|---|---|
| GDR ID | **1408**, https://gdr.openei.org/submissions/1408 |
| Title | Utah FORGE: Well 16A(78)-32 Stage 1 - Pressure Falloff Analysis |
| Authors | Hossein Kazemi, Balnur Mindygaliyeva, Kaveh Amini, Ozan Uzun (Colorado School of Mines). The title slide lists "Kaveh Amini, Ilker Uzun, Balnur Mindygaliyeva, Advised by Dr. Kazemi" |
| Year | 2022 (data from 4 Aug 2022; submitted 4 Aug 2022) |
| DOI | none shown on the page |
| Licence | CC BY 4.0, as above |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `CSM FORGE 16A(78)-32 Stage 1 - Pressure falloff Analysis_8.04.2022 (1).pdf` | 1,220,547 | `70a6d388ae4551012b21af4ef29154ae0a0b8bfa47e7b71807229ac5be8383d7` | published interpretation only (PUBLISHED.md); same SHA-256 as in the repository's `DATA.md` |

### 3. Well 16B(78)-32 minifracs, June–July 2023 (data)

| | |
|---|---|
| GDR ID | **1570**, https://gdr.openei.org/submissions/1570 |
| Title | Utah FORGE 2439: Well 16B(78)-32 Field-Test Data from Mini-Frac Tests |
| Authors | Mark Kelley, Stuart Skopec, Sanjay Mawalkar, Samin Raziperchikolaee, Jorge Barrios (Battelle Memorial Institute) |
| Year | 2023 (data from 2 Jul 2023; submitted 3 Jan 2024; last updated 13 Mar 2025) |
| DOI | 10.15121/2278823 |
| Licence | CC BY 4.0, as above |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `Baker Hughes Minifrac.zip` ("Mini-Frac Test Data.zip" on the page) | 7,506,925 | `ae07b973b1e9d90dabef58fd95c24222457b1ba0e66e4fef2afb00fe04541290` | seven LAS files `MF-n (...)/MF_stationn_xxxxftMD_FINAL.las`, 0.125 s: `APQJ` interval gauge pressure (psi), `PTFRC` pump rate (cc/s), `SPEP` packer pressure, `RTDQJ` gauge temperature; same SHA-256 as in the repository's `DATA.md` |
| `Readme.docx` | 278,971 | `e953e9039fc659b1a746bea3922a2a519fda152bdb19c3287a9ca776d826a96c` | station depths (MD; TVD) and the field timeline |
| `Baker Hughes Logs.zip` (2.72 GB) | not downloaded | | over the 300 MB limit and not needed (image, acoustic, caliper and temperature logs). URL: https://gdr.openei.org/files/1570/Baker%20Hughes%20Logs.zip, to be fetched at run time if ever wanted |

### 4. Well 16B(78)-32 minifracs (report)

| | |
|---|---|
| GDR ID | **1596**, https://gdr.openei.org/submissions/1596 |
| Title | Utah FORGE 2439: Report on Minifrac Tests for Stress Characterization |
| Authors | Mark Kelley, Samin Raziperchikolaee, Stuart Skopec, Jorge Barrios (Battelle Memorial Institute); Fatmir Likrama (Baker Hughes) |
| Year | 2024 (data from 22 Feb 2024; submitted 19 Apr 2024) |
| DOI | none shown on the page |
| Licence | CC BY 4.0, as above |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `Battelle-2-2439-AF1_Milestone 3.4 (In-Situ Stress Measurement) Report.pdf` ("Minifrac Test Report.pdf" on the page, 139 pages) | 22,530,090 | `97ad150007031670bf968a72b41105b64afa7f9d4639558e3e534a3ce6763eea` | published ISIP, closure, breakdown, re-opening and propagation pressures per cycle (PUBLISHED.md); same SHA-256 as in the repository's `DATA.md` |

### 5. Well 58-32 (MU-ESW1), September 2017 injection tests (data)

| | |
|---|---|
| GDR ID | **1109**, https://gdr.openei.org/submissions/1109 |
| Title | Utah FORGE: Well 58-32 Injection Test Data |
| Authors | Robert Podgorney (Idaho National Laboratory), John McLennan (Energy and Geoscience Institute at the University of Utah) |
| Year | 2018 (data from 7 Dec 2018; submitted 7 Dec 2018; last updated 9 Mar 2020) |
| DOI | 10.15121/1495401 |
| Licence | CC BY 4.0, as above |
| Page description | "This submission contains pressure and flow time series data from the reservoir testing of Well 58-32. These activities were part of the Utah FORGE Phase 2B site suitability confirmatory testing." |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `58-32_Phase2B_injection_data_pressure.csv` | 2,373,501 | `958dbaf67badc27460d8510e02779c930ff65c67f49bd007dd50459d434d5c44` | `Time (hr)`, `Pressure (psi)`, `Pressure (MPa)` |
| `58-32_Phase2B_injection_data_flow.csv` | 1,519,992 | `8e2b9e07371821ed7ce2bf3e02c64b745b46cb328da3d742a7253aca398ca3f8` | `Time (hr)`, `Flow (barrel/min)`, `Flow (Liter/min)` |

The files give no date, gauge type or gauge depth. The date (September 2017) and the cycle sequence come from GDR 1146
and Xing et al. (2020), see PUBLISHED.md.

### 6. Well 58-32 stress logging spreadsheet

| | |
|---|---|
| GDR ID | **1032**, https://gdr.openei.org/submissions/1032 |
| Title | Utah FORGE: Stress Logging Data |
| Authors | John McLennan (Energy and Geoscience Institute at the University of Utah) |
| Year | 2018 (data from 14 Mar 2018; submitted 14 Mar 2018) |
| DOI | 10.15121/1452760 |
| Licence | CC BY 4.0, as above |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `58-32 stress logging data.xlsx` | 833,706 | `ad34490ecfe2dc52cc432ba465c6e46fef2e2e7b424f795b89e2e876d79a8e3f` | the "Measured - Minimum", "Measured - Maximum" and "Pore Pressure" points plotted on its stress charts (PUBLISHED.md); no series extracted |

### 7. Well 58-32 stimulation conference paper

| | |
|---|---|
| GDR ID | **1146**, https://gdr.openei.org/submissions/1146 |
| Title | Utah FORGE: Well 58-32 Stimulation Conference Paper and Data |
| Authors (GDR) | Sharon Best (Geothermal Resource Group) |
| Paper | Moore, J., McLennan, J., Pankow, K., Simmons, S., Podgorney, R., Wannamaker, P., Jones, C., Rickard, W., Xing, P. (2020). The Utah Frontier Observatory for Research in Geothermal Energy (FORGE): A Laboratory for Characterizing, Creating and Sustaining Enhanced Geothermal Systems. Proceedings, 45th Workshop on Geothermal Reservoir Engineering, Stanford University, SGP-TR-216 |
| Year | 2019 (data from 24 Apr 2019; submitted 25 Jun 2019); paper 2020 |
| DOI | 10.15121/1542062 |
| Licence | CC BY 4.0, as above (the paper's own copyright is not stated in the PDF: not verified) |

| File | Bytes | SHA-256 | Used for |
|---|---|---|---|
| `Moore_UtahFORGE_overview_Stanford_2020.pdf` | 1,884,452 | `ceb65f47f347eb6bf5dfce3d3a938362903cbfc3c41ed0729027974a1b2854c3` | dates of the 2017 tests, 2017 and 2019 Shmin gradients, 2019 cycle table (PUBLISHED.md) |

Also found but **not downloaded**: GDR 1149 "Utah FORGE: Well 58-32 Stimulation Data" (2019 open-hole and perforation
stimulations; Pason surface data and Spartek/Badger downhole PT gauge runs, 61.5 MB in 16 files, CC BY 4.0,
DOI 10.15121/1542650, https://gdr.openei.org/submissions/1149). It is the source to use for the 2019 58-32 falloffs if
wanted; its downhole gauges are said to have failed in 2019 (Xing et al. 2020, read through a web reader, not verified).

**Checked again on 29 November 2026, before any analysis, and stopped.** The comparison needs the depth of the
downhole gauge. The submission's record (GDR 1149; also its OSTI record 1542650 and its data.gov catalogue record,
which carry the same file list and the licence https://creativecommons.org/licenses/by/4.0/) describes 16 files: Pason
surface data for the open-hole, lower-perforation and upper-perforation stimulations, and Spartek memory
pressure-temperature gauge runs (one "below the packer"; "the upper tool failed sometime on 30 April"). No gauge depth,
packer depth or perforation depth is stated in the description or in any file description. The licence is verified;
the gauge depth is not. Under this case's rule the 2019 falloffs are therefore not interpreted and no file was
downloaded. What would settle it: a stated gauge (or packer) depth in the files' own readme texts or in a Utah FORGE
report, read and quoted with its page.

### External publication (not GDR)

Xing, P., McLennan, J., Moore, J. (2020). In-Situ Stress Measurements at the Utah Frontier Observatory for Research in
Geothermal Energy (FORGE) Site. *Energies* 13(21), 5842, https://doi.org/10.3390/en13215842,
https://mdpi.com/1996-1073/13/21/5842. Read on the web (not downloaded). The page's metadata gives the licence as
`https://creativecommons.org/licenses/by/3.0/`; the article's own licence sentence was **not verified**. Only numbers are
quoted from it (PUBLISHED.md).

## Clean files (`data/`)

Common columns: `time_s` (s from the start of the first injection of that test; negative = before), `pressure_MPa`
(psi × 0.00689475729), `rate_m3_min` (injection positive). Conversions and every choice are in `data/conversions.json`.

### `16A_stage1_surface.csv`: 16A(78)-32 stage 1, 16–17 April 2022

* **Pressure: surface** (wellhead / treating line), psi gauge as recorded, not corrected to bottom hole. The interval is
  the open hole below the 7-in casing shoe at 10,787 ft MD (check-shot perforation 10,826–10,828 ft MD; ~8,512 ft TVD,
  68° from vertical, per GDR 1408 slide 4).
* Rows from −40 s to 23,572 s, 1 s sampling. `source` = `liberty_treating_pressure` (Liberty `A1: Treating Pressure`,
  −40 to 10,386 s) then `pason_wellhead_pressure` (rig EDR `WELLHEAD PSI (PSI (G))`, 10,387 to 23,572 s).
* Rate: Liberty `Slurry Rate` (bpm × 0.158987294928). Pumping 0–8,371 s (step-up 5→50 bpm, step-down 25→5 bpm);
  shut-in from 8,371 s; rate is 0 in the Pason part (shut in, EOJ report). Integrated slurry 4,317 bbl (686.4 m³);
  the service company's summary gives 4,261 bbl clean fluid.
* t0 = Liberty record minute 21.1667, the first sample (after the well was opened to the line) where treating pressure
  exceeds the static 2,359 psi by 20 psi. The Liberty record before minute 20.5 (line bleed-down and pressure test,
  line not open to the well) is dropped.
* The two clocks differ by 3,466 s (the Liberty header says 21:35:57; aligned to the Pason clock by least squares over
  548 overlapping seconds of shut-in pressure: RMS 4.9 psi, mean offset 0.5 psi). Injection then starts at 20:59:21
  Pason time, matching the service company's "Start Time: 08:58 PM".
* The record ends at 03:32:14 Pason time, 5 s before the first sudden pressure drops of the valve work that precedes
  flowback (flow meter reads from 03:35:58). Falloff length: ~15,200 s (4.2 h).
* Check: 4,023 psi at shut-in, 3,718 psi at 5 min, 3,584 psi at 10 min, 3,486 psi at 15 min, against the service
  company's 4,019 / 3,715 / 3,582 / 3,501 psi (PUBLISHED.md).

### `16B_MF1_downhole.csv` … `16B_MF7_downhole.csv`: 16B(78)-32 minifracs, 28 June – 2 July 2023

* **Pressure: downhole**, `APQJ` "1970JB Quartzdyne gauge pressure" in the straddle-packer interval (LAS unit psi; the
  file does not say absolute or gauge). Gauge at the station depth:

  | File | Test | Station MD; TVD (ft, Readme) | LAS date | Record (s) | t0 = LAS time (s) |
  |---|---|---|---|---|---|
  | `16B_MF1_downhole.csv` | MF-1 | 5657; 5655.2 | 28 Jun 2023 04:00:35 (Z-7) | 6,593.5 | 1,358.6 |
  | `16B_MF2_downhole.csv` | MF-2 | 5495; 5494 | 28 Jun 2023 07:03:31 | 15,391 | 1,714.0 |
  | `16B_MF3_downhole.csv` | MF-3 | 5202; 5201.1 | 28 Jun 2023 12:30:55 | 15,559 | 1,439.0 |
  | `16B_MF4_downhole.csv` | MF-4 | 5980; 5966.2 | 1 Jul 2023 08:57:52 | 8,888 | 860.0 |
  | `16B_MF5_downhole.csv` | MF-5 | 5919; 5909 | 1 Jul 2023 11:47:36 | 11,174.5 | 1,117.5 |
  | `16B_MF6_downhole.csv` | MF-6 | 5639; 5637.6 | 1 Jul 2023 16:50:35 | 8,883.75 | 971.75 |
  | `16B_MF7_downhole.csv` | MF-7 | 5616; 5614.7 | 2 Jul 2023 06:31:49 | 18,895 | 848.0 |

* 1-s rows taken from the 0.125-s record (every 8th sample, not averaged, so shut-in pressures stay sharp).
* Columns: `time_s`, `pressure_MPa`, `rate_m3_min`, `phase`, `pump_rate_m3_min`, `packer_pressure_MPa` (`SPEP`),
  `gauge_temp_C` (`RTDQJ`), `record_time_s` (LAS `TIME`).
* **Rate sign is inferred.** `PTFRC` ("Rate (injection and flowback)", cc/s) is ≥ 0 whether the RCX pump injects into
  the interval, withdraws from it (flowback, which the report says was done after most cycles) or inflates/deflates the
  packers. `phase` (inject / withdraw / packer_or_other / off) comes from `label_16b()` in `build_data.py`: pulsed
  pumping = withdrawal; pumping with interval pressure at its pre-test baseline = packer work; otherwise the sign of the
  pressure trend over ±60 s; plus seven hand-set overrides (`OVERRIDES_16B`, mostly post-breakdown injection where
  pressure falls while the pump still injects). `rate_m3_min` = `pump_rate_m3_min` × (+1 inject, −1 withdraw, 0 other).
  `pump_rate_m3_min` keeps the unsigned record. `t0` is the first `inject` sample.
* Check against the report's injected volumes per cycle (litres, report → this labelling): MF-1 5.4 → 5.7, 4.3 → 4.3
  (incl. 0.24 L labelled packer_or_other at the start); MF-2 2.95 → 3.2, 5.44 → 5.4, 7.77 → 7.5; MF-3 2.68 → 2.4,
  8.85 → 8.9, 9.73 → 9.6, 13.27 → 13.2; MF-4 2.95 → 2.7, 11.51 → 10.7 (+1.7 L packer_or_other), 9.73 → 8.9 (+2.6);
  MF-5 4.02 → 3.75, 10.61 → 8.5 (+2.1), 8.84 → 10.2, 22.44 → 17.2; MF-6 11.5 → 13.1, 7 → 8.9; MF-7 22.87 → 22.3,
  28.32 → 27.5, 30 → 29.3; withdrawals MF-7 14.75/21.15/13 → 15.0/20.7/13.3, MF-5 0.88/3.37/2.37 → 0.85/3.30/2.36.
  The shut-in pressures read from these files at the end of each injection agree with the report's ISIPs (e.g. MF-2:
  3,311 / 3,254 / 3,327 psi against 3,312 / 3,249 / 3,327 psi). Where the report says the packer lost its seal
  (MF-5 cycle 4, MF-6 cycle 2) the labels are not meaningful.

### `58-32_2017_downhole.csv`: 58-32 open hole, September 2017

* **Pressure: probably downhole, gauge depth not verified.** The GDR page does not say where the gauge was. The record
  reads ~11.8 psi at file time 0, climbs in steps over ~7.5 h to a steady ~3,110 psi before the first injection, and
  falls back to ~14 psi at the end: it behaves like a memory gauge run into and out of the well (inference). The tests were
  in the open hole from the 9-5/8-in casing shoe to TD (45 m / 147 ft per GDR 1146; 2248–2294 m MD per Xing et al. 2020, read through a web reader).
* Rows: −47,349 to 164,292 s (58.8 h of file time), pressure every 3 s (some 1, 2, 5 and 30 s). t0 = first non-zero
  flow, file time 13.1525 h.
* Rate: `Flow (barrel/min)` × 0.158987294928, 0.1 bpm resolution, merged to the pressure times (last flow sample within
  2 s). NaN where the flow file has no record (before 13.1525 h and after 37.6489 h; the pressure shows the well shut in
  after 37.65 h).
* `cycle`: C1–C8, inferred by matching the injected volume of each flow event to Xing et al. (2020) Table A1 (m³, Table
  A1 → flow file): C1 n/a → 0.04, C2 0.4 → 0.47, C3 0.7 → 0.73, C4 1.6 → 1.70, C5 10.7 → 10.60, C6 0.6 → 0.55,
  C7 12.2 → 12.07, C8 13.8 → 21.64 (C8 does not match: the flow file has 1.21 m³ at 36.67 h and 20.43 m³ from 37.24 to
  37.65 h). Long falloffs: after C5 (~10.1 h, to C6) and after C8 (from 37.65 h to about 52.5 h file time, ~14.8 h,
  when the gauge starts to come out).

## Uncertain or not verified

* 58-32 2017: gauge depth and type (not stated in GDR 1109), whether the pressure is absolute (start value ~11.8 psi
  suggests absolute), and the C8 volume mismatch.
* 16B: absolute vs gauge pressure in the LAS (not stated); the rate sign (inferred, see above).
* 16A: bottom-hole pressure is not given in GDR 1379; GDR 1408 used a bottom-hole treating pressure whose derivation is
  not stated on the slides.
