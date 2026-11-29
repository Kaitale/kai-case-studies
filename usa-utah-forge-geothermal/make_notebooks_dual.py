"""Builds the Utah FORGE notebook 09 (run: python make_notebooks_dual.py, then execute it).

Notebook 09 moves the published forecasts to the dual-continuum heat model (heat conducting out of the rock blocks),
under the definitions and the pass rule written and committed before any run (09_PASS_RULE.md), and reports the
decision chart's full-run checks at 75 m and 800 m (09_DECISION_RANGE_RULE.md). Phase 6 (notebook 7) and phase 7 D
(notebook 8) stay as they were. The published numbers are written once to results/published_dual.json
(python make_notebooks_dual.py --publish computes them from results/kai_engine_dual.json and, when present,
results/kai_engine_decision_checks.json); the notebook stops if a re-run moves any of them."""
import nbformat as nbf

from make_notebooks import nb

SETUP9 = """import json, math, pathlib, warnings
import numpy as np, pandas as pd, matplotlib.pyplot as plt
warnings.filterwarnings("ignore")
plt.rcParams.update({"figure.dpi": 110, "axes.grid": False, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10,
                     "axes.titleweight": "bold", "axes.titlesize": 11, "legend.frameon": False, "savefig.bbox": "tight", "savefig.facecolor": "white"})
GOLD, CHARCOAL, GRANITE, BLUE, GREY = "#c9a227", "#26292e", "#b5838d", "#2a78d6", "#8a8f98"     # KAI energy palette
pathlib.Path("results").mkdir(exist_ok=True); pathlib.Path("figures").mkdir(exist_ok=True)
E = json.loads(pathlib.Path("results/kai_engine_dual.json").read_text())        # KAI engine run (simulated), this notebook
P6 = json.loads(pathlib.Path("results/kai_engine_phase6.json").read_text())     # the published case until now (notebook 7)
P7 = json.loads(pathlib.Path("results/kai_engine_phase7d.json").read_text())    # tracer versus heat (notebook 8)
S, RULE = E["summary"], E["rule"]
assert RULE["reference_run"] == P6["run_id"] and RULE["reproduces_run"] == P7["run_id"], "the rule refers to other runs"
QS, ENDS, PUB = ("5", "10", "20"), tuple(RULE["ends"]), RULE["published_end"]
INF = float("inf")
def num(v):                                   # "beyond run" (not reached in 30 years) counts as later than any number
    return v if isinstance(v, (int, float)) else INF
def pct(d, f="{:.1f}"):
    s = lambda v: f.format(v) if isinstance(v, (int, float)) else str(v)
    return f"{s(d['P50'])} ({s(d['P10'])} to {s(d['P90'])})"
def p3(values):                               # P10, P50, P90 of the members, recomputed here
    v = np.array([num(x) for x in values], float)
    kind = "lower" if np.isinf(v).any() else "linear"
    return {f"P{k}": float(np.percentile(v, k, method=kind)) for k in (10, 50, 90)}
OK = [m for m in E["members"] if m.get("ok")]
print(E["label"]); print("run id:", E["run_id"]); print("reference:", P6["run_id"], "| reproduces:", P7["run_id"])"""

VALID = """V = S["validity"]
v1, v2, v3 = V["V1_members"], V["V2_reproduces_7d"], V["V3_lte_limit"]
display(pd.DataFrame([
    {"check": "V1 members run", "result": f"{v1['ok']} of {S['members']}", "rule": f"at least {v1['needed']}", "pass": v1["pass"]},
    {"check": "V2 reproduces the phase 7 D run", "result": f"T30 within {v2['worst_dT30_c']:.4f} °C, first cooling within {v2['worst_dt_water5_rel'] * 100:.3f} %",
     "rule": f"{RULE['v2_max_abs_dT30_c']} °C and {RULE['v2_max_rel_dt_water5'] * 100:.0f} %", "pass": v2["pass"]},
    {"check": "V3 single-continuum limit (phase 6 member 0, 10 kg/s)",
     "result": f"mixed {v3['t_mixed5_years']:.4f} = water {v3['t_water5_years']:.4f} years (published {v3['published']['breakthrough_years']:.4f}); T30 {v3['T_prod_end_c']:.4f} °C",
     "rule": "equal; within 0.1 % and 0.01 °C of the published member", "pass": v3["pass"]}]))
# recomputed here from the members: every P50 of the 7 D file again
worst_T = max(abs(p3([m["forecast"][e][q]["T_prod_end_c"] for m in OK])["P50"] - P7["summary"]["forecast"][e][q]["T_prod_end_c"]["P50"]) for e in ENDS for q in QS)
worst_t = max(abs(p3([m["forecast"][e][q]["t_water5_years"] for m in OK])["P50"] / P7["summary"]["forecast"][e][q]["breakthrough_years"]["P50"] - 1) for e in ENDS for q in QS)
assert abs(worst_T - v2["worst_dT30_c"]) < 1e-9 and abs(worst_t - v2["worst_dt_water5_rel"]) < 1e-9
assert all(m["forecast"][e][q]["t_water5_years"] == m["forecast"][e][q]["breakthrough_years"] for m in OK for e in ENDS for q in QS)
assert S["valid"] == bool(v1["pass"] and v2["pass"] and v3["pass"])
print("valid:", S["valid"])"""

CURVES = """fig, ax = plt.subplots(1, 3, figsize=(12.5, 3.9), sharey=True)
for a, q in zip(ax, QS):
    F = S["forecast"][PUB][q]; x = np.array(F["series"]["years"])
    w, mx = F["series"]["T_water_c"], F["series"]["T_mixed_c"]
    a.fill_between(x, w["P10"], w["P90"], color=GOLD, alpha=0.22, lw=0)
    a.plot(x, w["P50"], color=GOLD, lw=2.4, label="produced water, dual continuum (P50, band P10–P90)")
    a.plot(x, mx["P50"], color=GRANITE, lw=1.8, ls="--", label="mixed (water + rock blocks) at the producer, P50")
    old = P6["corrected"]["cases"]["gdr1222_recommended"]["rates"][q]["T_prod_yearly_c"]["P50"]
    a.plot(np.arange(1, len(old) + 1), old, color=GREY, lw=1.5, ls=":", label="published until now (one temperature per cell), P50")
    a.axhline(60, color=BLUE, lw=1, ls=":"); a.set_title(f"{q} kg/s"); a.set_xlabel("years of circulation")
ax[0].set_ylabel("temperature at the producer, °C"); ax[0].legend(fontsize=7.5, loc="upper right")
fig.suptitle("Utah FORGE, 30 years: the water cools first, the rock at the producer later (simulated)", y=1.03)
fig.savefig("figures/forge_dual_continuum.png"); plt.show()"""

TABLE = """ROWS = (("start, °C", "T_prod_initial_c", "{:.1f}", "T_prod_initial_c"), ("after 1 year, °C", "T_prod_1y_c", "{:.1f}", None),
        ("after 5 years, °C", "T_prod_5y_c", "{:.1f}", None), ("after 10 years, °C", "T_prod_10y_c", "{:.1f}", None),
        ("after 30 years, °C", "T_prod_end_c", "{:.1f}", "T_prod_end_c"), ("heat in year 1, MWth", "power_initial_mw", "{:.2f}", "power_initial_mw"),
        ("heat after 30 years, MWth", "power_end_mw", "{:.2f}", "power_end_mw"),
        ("first cooling of the produced water (5 %), years", "t_water5_years", "{:.2f}", "breakthrough_years"),
        ("thermal breakthrough at the producer (mixed, 5 %), years", "t_mixed5_years", "{:.2f}", "breakthrough_years"))
PB = S["published"]
tab = []
for q in QS:
    ref = RULE["reference"][q]
    for label, key, f, rk in ROWS:
        d = PB["rates"][q][key]
        mine = p3([m["forecast"][PUB][q][key] for m in OK])                 # recomputed from the members
        assert abs(mine["P50"] - num(d["P50"])) < 1e-9 or (math.isinf(mine["P50"]) and math.isinf(num(d["P50"]))), (q, key)
        old = ref[rk] if rk else None
        if old is None:
            ch = ""
        elif "°C" in label:
            ch = f"{num(d['P50']) - old:+.1f} °C"
        else:
            ch = f"{(num(d['P50']) / old - 1) * 100:+.0f} %"
        tab.append({"rate, kg/s": q, "quantity": label, "dual continuum, P50 (P10 to P90)": pct(d, f),
                    "published until now (phase 6), P50": "" if old is None else f.format(old), "change": ch})
display(pd.DataFrame(tab))
print("published range:", PB["range"], "| members:", S["ok"])"""

SCORE = """s1, s2 = S["S1_transport_aperture"], S["S2_like_for_like"]
rows = []
for q in QS:
    mid = num(S["forecast"][PUB][q]["t_mixed5_years"]["P50"])
    spread = max(abs(num(S["forecast"][e][q]["t_mixed5_years"]["P50"]) / mid - 1) for e in ENDS)        # recomputed
    rel = mid / RULE["reference"][q]["breakthrough_years"] - 1
    assert abs(spread - s1["rates"][q]["spread_rel"]) < 1e-9 and abs(rel - s2["rates"][q]["change_rel"]) < 1e-9
    assert s1["rates"][q]["pass"] == (spread <= RULE["s1_max_rel_spread_t_mixed5"]) and s2["rates"][q]["pass"] == (abs(rel) <= RULE["s2_max_rel_dbreakthrough"])
    rows.append({"rate, kg/s": q, "S1: spread of the mixed breakthrough over f_lo, f_mid, f_hi": f"{spread * 100:.1f} %", "S1": "pass" if s1["rates"][q]["pass"] else "fail",
                 "mixed breakthrough P50, years": round(mid, 2), "published (phase 6), years": RULE["reference"][q]["breakthrough_years"],
                 "S2: change": f"{rel * 100:+.0f} %", "S2": "pass" if s2["rates"][q]["pass"] else "fail"})
display(pd.DataFrame(rows))
assert s1["pass"] == all(r["S1"] == "pass" for r in rows) and s2["pass"] == all(r["S2"] == "pass" for r in rows)
want = "not determined" if not S["valid"] else ("breakthrough stands like for like" if s2["pass"] else "breakthrough moved")
assert S["verdict"] == want
print(f"S1 (≤ {RULE['s1_max_rel_spread_t_mixed5'] * 100:.0f} %): {'pass' if s1['pass'] else 'fail'}   S2 (≤ {RULE['s2_max_rel_dbreakthrough'] * 100:.0f} %): {'pass' if s2['pass'] else 'fail'}")
print("VERDICT:", S["verdict"].upper())"""

PRESS = """old = P6["corrected"]["cases"]
reg, cau = old["gdr1222_recommended"], old["gdr1596_unadjusted"]
rows = [{"Shmin": "regional gradient (GDR 1222), 17.0 MPa/km", "rate, kg/s": q, "members below Shmin for 30 years, dual continuum": f"{S['forecast'][PUB][q]['feasible_members']} of {S['ok']}",
         "published until now": f"{reg['rates'][q]['feasible_members']} of 20",
         "30-year highest injector pressure, MPa": pct(S["forecast"][PUB][q]["injector_bhp_max_mpa"]), "published until now, MPa": f"{reg['rates'][q]['injector_bhp_max_mpa']['P50']:.1f}"} for q in QS]
C = S["cautious"]
rows += [{"Shmin": f"16B minifracs as measured (GDR 1596), {C['gradient_mpa_per_km']:.1f} MPa/km", "rate, kg/s": q,
          "members below Shmin for 30 years, dual continuum": f"{C['rates'][q]['feasible_members']} of {S['ok']}", "published until now": f"{cau['rates'][q]['feasible_members']} of 20",
          "30-year highest injector pressure, MPa": pct(C["rates"][q]["injector_bhp_max_mpa"]), "published until now, MPa": f"{cau['rates'][q]['injector_bhp_max_mpa']['P50']:.1f}"} for q in C["rates"]]
display(pd.DataFrame(rows))
MF, MFC = S["max_feasible_rate_kg_s"][PUB], C["max_feasible_rate_kg_s"]
assert abs(p3([m["max_feasible_rate_kg_s"][PUB] for m in OK])["P50"] - MF["P50"]) < 1e-9 and abs(p3([m["cautious"]["max_feasible_rate_kg_s"] for m in OK])["P50"] - MFC["P50"]) < 1e-9
print(f"highest rate below Shmin for 30 years, regional gradient: {pct(MF)} kg/s (published until now {pct(reg['max_feasible_rate_kg_s'])})")
print(f"highest rate below Shmin for 30 years, 16B minifracs as measured: {pct(MFC)} kg/s (published until now {pct(cau['max_feasible_rate_kg_s'])})")
lam6 = np.array([m["stim_aperture_factor"]["corrected"] for m in P6["members"]][:len(OK)]); lam9 = np.array([m["ends"][PUB]["stim_aperture_factor"] for m in OK])
APER = p3((lam9 / lam6).tolist())
print(f"stimulated-aperture factor, dual continuum against phase 6 (both fitted to the same August 2024 pressure): × {pct(APER, '{:.2f}')}")"""

DECN = """DCP = pathlib.Path("results/kai_engine_decision_checks.json")
DC = json.loads(DCP.read_text()) if DCP.exists() else None
if DC is None:
    print("the 75 m and 800 m checks were not run: the trained range stays 100–600 m (notebook 8)")
else:
    assert DC["rule"]["reference_run"] == P6["run_id"]
    v = DC["validity"]["DV1_reproduces_phase6"]
    print(f"D-V1: rebuilt chart within {v['chart_max_abs_c']:.4f} °C of the published one, the three published checks within {v['checks_max_abs_c']:.4f} °C: {'pass' if v['pass'] else 'FAIL'}")
    rows = [{"spacing, m": c["spacing_m"], "rate, kg/s": c["rate_kg_s"], "full runs P50, °C": round(c["full_P50_c"], 1), "surrogate P50, °C": round(c["surrogate_P50_c"], 1),
             "difference, °C": round(c["surrogate_P50_c"] - c["full_P50_c"], 1), "rule": "(phase 6, no rule)"} for c in DC["published_checks"]]
    for end, e in DC["ends"].items():
        for r in e["rows"]:
            d = np.median(next(c for c in DC["checks"] if c["spacing_m"] == r["spacing_m"] and c["rate_kg_s"] == r["rate_kg_s"])["full_members_c"])   # recomputed
            assert abs(d - r["full_P50_c"]) < 1e-9 and abs((r["surrogate_P50_c"] - d) - r["dP50_c"]) < 1e-9
            assert r["pass"] == (abs(r["dP50_c"]) <= DC["tolerance_c"] and r["fallback"] == 0 and r["full_runs_ok"] >= DC["rule"]["min_full_runs"])
            rows.append({"spacing, m": r["spacing_m"], "rate, kg/s": r["rate_kg_s"], "full runs P50, °C": round(r["full_P50_c"], 1), "surrogate P50, °C": round(r["surrogate_P50_c"], 1),
                         "difference, °C": round(r["dP50_c"], 1), "rule": "pass" if r["pass"] else "fail"})
        assert e["pass"] == all(r["pass"] for r in e["rows"])
    display(pd.DataFrame(rows))
    want = [75.0 if DC["ends"]["75"]["pass"] else 100.0, 800.0 if DC["ends"]["800"]["pass"] else 600.0] if DC["valid"] else [100.0, 600.0]
    assert DC["trained_range_m"] == want
    print(f"limit {DC['tolerance_c']:.2f} °C; verdict: {DC['verdict']}; trained range {DC['trained_range_m'][0]:.0f}–{DC['trained_range_m'][1]:.0f} m")"""

NOW = """now = {"valid": S["valid"], "verdict": S["verdict"], "members_ok": S["ok"], "s1_pass": s1["pass"], "s2_pass": s2["pass"], "range": PB["range"],
       "v2_worst_dT30_c": v2["worst_dT30_c"], "v2_worst_dt_rel": v2["worst_dt_water5_rel"], "v3_t_mixed5": v3["t_mixed5_years"], "v3_T30": v3["T_prod_end_c"]}
KEYS = ("T_prod_initial_c", "T_prod_1y_c", "T_prod_5y_c", "T_prod_10y_c", "T_prod_end_c", "T_mixed_end_c", "power_initial_mw", "power_end_mw",
        "injector_bhp_max_mpa", "t_water5_years", "t_mixed5_years", "t_water10_years", "t_mixed10_years", "t_water25_years", "t_mixed25_years")
for q in QS:
    R = PB["rates"][q]
    for k in KEYS:
        for p in ("P10", "P50", "P90"):
            now[f"{k}_{q}_{p}"] = R[k][p]
    now[f"feasible_{q}"] = R["feasible_members"]
    for k, v in R["change"].items():
        now[f"change_{k}_{q}"] = v
    now[f"s1_spread_{q}"] = s1["rates"][q]["spread_rel"]; now[f"s2_pass_{q}"] = s2["rates"][q]["pass"]
    for e in ENDS:
        now[f"t_mixed5_{e}_{q}_P50"] = S["forecast"][e][q]["t_mixed5_years"]["P50"]
        now[f"T30_{e}_{q}_P50"] = S["forecast"][e][q]["T_prod_end_c"]["P50"]
for p in ("P10", "P50", "P90"):
    now[f"maxrate_regional_{p}"] = MF[p]; now[f"maxrate_cautious_{p}"] = MFC[p]; now[f"aperture_ratio_{p}"] = APER[p]
for q in C["rates"]:
    now[f"cautious_feasible_{q}"] = C["rates"][q]["feasible_members"]
    for p in ("P10", "P50", "P90"):
        now[f"cautious_T30_{q}_{p}"] = C["rates"][q]["T_prod_end_c"][p]; now[f"cautious_t_mixed5_{q}_{p}"] = C["rates"][q]["t_mixed5_years"][p]
if DC is not None:
    now.update({"decision_valid": DC["valid"], "decision_verdict": DC["verdict"], "trained_lo_m": DC["trained_range_m"][0], "trained_hi_m": DC["trained_range_m"][1],
                "decision_tolerance_c": DC["tolerance_c"]})
    for end, e in DC["ends"].items():
        now[f"decision_pass_{end}"] = e["pass"]
        for r in e["rows"]:
            tag = f"{r['spacing_m']:.0f}_{r['rate_kg_s']:.0f}"
            now[f"decision_full_{tag}"] = r["full_P50_c"]; now[f"decision_surrogate_{tag}"] = r["surrogate_P50_c"]"""

WEB = """def band(d):
    return {k: d[k] for k in ("P10", "P50", "P90")}
reg6 = P6["corrected"]["cases"]["gdr1222_recommended"]
web = {"run_id": E["run_id"], "reference_run": P6["run_id"], "reproduces_run": P7["run_id"], "committed": RULE["committed"], "members": S["ok"],
       "valid": S["valid"], "verdict": S["verdict"], "range": PB["range"],
       "validity": {"v2_dT30_c": v2["worst_dT30_c"], "v2_dt_rel": v2["worst_dt_water5_rel"], "v3_years": v3["t_mixed5_years"], "v3_published_years": v3["published"]["breakthrough_years"]},
       "s1": {"pass": s1["pass"], "limit": RULE["s1_max_rel_spread_t_mixed5"], "spread": {q: s1["rates"][q]["spread_rel"] for q in QS}},
       "s2": {"pass": s2["pass"], "limit": RULE["s2_max_rel_dbreakthrough"], "rates": {q: {"pass": s2["rates"][q]["pass"], "change": s2["rates"][q]["change_rel"]} for q in QS}},
       "rates": {q: {**{k: band(PB["rates"][q][k]) for k in KEYS}, "feasible_members": PB["rates"][q]["feasible_members"], "change": PB["rates"][q]["change"],
                     "reference": RULE["reference"][q], "feasible_before": reg6["rates"][q]["feasible_members"],
                     "bhp_before": band(reg6["rates"][q]["injector_bhp_max_mpa"]),
                     "yearly": {"T_water": {p: [float(np.interp(y, S["forecast"][PUB][q]["series"]["years"], S["forecast"][PUB][q]["series"]["T_water_c"][p])) for y in range(1, 31)] for p in ("P10", "P50", "P90")},
                                "T_mixed_P50": [float(np.interp(y, S["forecast"][PUB][q]["series"]["years"], S["forecast"][PUB][q]["series"]["T_mixed_c"]["P50"])) for y in range(1, 31)],
                                "MW": {p: np.percentile(np.array([m["forecast"][PUB][q]["power_yearly_mw"] for m in OK]), int(p[1:]), axis=0).tolist() for p in ("P10", "P50", "P90")},
                                "T_before_P50": reg6["rates"][q]["T_prod_yearly_c"]["P50"]}}
                 for q in QS},
       "shmin": {"regional": {"gradient_mpa_per_km": 17.0, "shmin_top_16A_mpa": reg6["shmin_top_16A_mpa"], "max_rate": band(MF), "max_rate_before": band(reg6["max_feasible_rate_kg_s"])},
                 "cautious": {"gradient_mpa_per_km": C["gradient_mpa_per_km"], "shmin_top_16A_mpa": cau["shmin_top_16A_mpa"], "max_rate": band(MFC),
                              "max_rate_before": band(cau["max_feasible_rate_kg_s"]),
                              "feasible_members": {q: C["rates"][q]["feasible_members"] for q in C["rates"]},
                              "feasible_before": {q: cau["rates"][q]["feasible_members"] for q in C["rates"]}}},
       "aperture_ratio": APER,
       "decision": None if DC is None else {"run_id": DC["run_id"], "valid": DC["valid"], "verdict": DC["verdict"], "trained_spacing_m": DC["trained_range_m"],
                                             "tolerance_c": DC["tolerance_c"], "committed": DC["rule"]["committed"],
                                             "rows": [{**{k: r[k] for k in ("spacing_m", "rate_kg_s", "full_P50_c", "surrogate_P50_c", "dP50_c", "pass")}, "end": end}
                                                      for end, e in DC["ends"].items() for r in e["rows"]],
                                             "ends": {end: e["pass"] for end, e in DC["ends"].items()}}}"""

CHECK = """published = PUBLISHED_NB9
assert set(published) == set(now), sorted(set(published) ^ set(now))
for k, v in published.items():
    x = now[k]
    if isinstance(v, (str, bool)) or v is None or x is None or isinstance(x, str):
        assert x == v, (k, x, v)
    else:
        assert abs(x - v) <= 0.02 * abs(v) + 0.01, (k, x, v)
pathlib.Path("results/nb9_dual_continuum.json").write_text(json.dumps({"published": now, "web": web, "run_id": E["run_id"]}, indent=1))
print(f"all {len(published)} published numbers reproduced")"""

nb9 = nb([
("md", """# 9 · The forecasts on the dual-continuum heat model, with two breakthrough times

**KAI-GeoEnergy · KAI Reservoir Lab · Utah FORGE, Milford, Utah (USA)**

Notebook 8 failed its rule. With heat conducting out of the rock blocks (a dual continuum: the fracture water and the rock between the fractures each have their own temperature), the produced water cools 5 % far earlier than the published case said, while the 30-year temperature barely moves. The change came from the heat model, not from the tracer match. On 29 Nov 2026 KAI decided to move the published forecasts to that model. This notebook does it.

**The definitions and the pass rule were written and committed before any run** ([09_PASS_RULE.md](09_PASS_RULE.md), 29 Nov 2026) and are not changed here. Notebooks 7 and 8 stay as they were; the notebook 8 verdict stays *fail* under its own rule.

**Two times, always shown together:**

* **First cooling of the produced water**: years until the produced water has fallen 5 % of the way from its starting temperature to the reinjection temperature (60 °C). This is the definition of notebooks 3 to 8, unchanged. It is what a thermometer at the well would see.
* **Thermal breakthrough at the producer**: the same 5 %, on the *mixed* temperature at the producer: the fracture water and the rock blocks of the producing cells, weighted by heat capacity. With one temperature per cell (notebooks 3 to 7) the mixed temperature is the cell temperature, so this is the earlier definition carried over, and it can be compared with the published breakthrough like for like. **It is not measured at a well.**

The model is exactly the model of notebook 8: eight rock shells per cell, a transport aperture b_t = f · b_h matched to the 2024 tracers (each member's own f_lo, f_mid, f_hi, read from the notebook 8 results), the hydraulic aperture refitted to the August 2024 pressure, Barton–Bandis apertures, the corrected starting temperatures of notebook 7, 35 m cells, reinjection at 60 °C, 20 members.

Everything modelled is **simulated** (KAI engine TPFA solver). Data: Utah FORGE, U.S. Department of Energy, via the Geothermal Data Repository (OpenEI), CC BY 4.0."""),
("code", SETUP9),
("md", """## 1 · Is the run valid?

Three checks set in the rule. If any fails, the result is "not determined" and nothing is published.

* **V1**: at least 15 of 20 members run.
* **V2**: the run reproduces notebook 8 (same model, so the same numbers).
* **V3**: where there is one temperature per cell, the new definition must give the old answer: a published member is re-run on the single-continuum model."""),
("code", VALID),
("md", """## 2 · What the producer sees over 30 years

Gold: the produced water, with its P10–P90. Dashed: the mixed temperature at the producer. Dotted grey: the case as published until now (one temperature per cell)."""),
("code", CURVES),
("md", """## 3 · The new published numbers, with the change from the published case

P50 with P10–P90 over the 20 members, at the middle of each member's tracer-matched range (f_mid). Every P50 is recomputed here from the members."""),
("code", TABLE),
("md", """## 4 · The two scored statements

* **S1**: the transport aperture does not matter for the mixed breakthrough (P50 at f_lo and f_hi within 5 % of f_mid). If it fails, every published P10–P90 is widened to cover the three.
* **S2**: the published breakthrough stands, like for like (mixed breakthrough P50 within 15 % of the published one at each rate; the notebook 8 threshold). Pass or fail, the new numbers replace the old ones; the rule decides only how the page words it."""),
("code", SCORE),
("md", """## 5 · The pressure limit

The injector must stay below the minimum horizontal stress (Shmin). The rule set no threshold here; the numbers are reported with their change. Part of this was already in the notebook 8 results (the regional gradient); the 16B-minifrac case is new."""),
("code", PRESS),
("md", """**Reading, with a caution.** In both models the stimulated apertures are fitted to the same measured pressure difference of August 2024. In the dual-continuum model the fracture water near the injector is already cold, and so more viscous, during that test; to match the same pressure the fitted apertures come out wider (the factor above). Over 30 years the single-continuum model then cools whole cells and its pressure climbs further than the dual-continuum one does. So the dual-continuum model allows a higher rate under the regional stress gradient. That rests on one 30-day test and on a model whose fracture spacing is uncertain; under the stress measured in 16B the cautious limit is the row above."""),
("md", """## 6 · The decision chart: full-run checks at 75 m and 800 m

Notebook 8 drew only 100–600 m of the decision chart solid, because that is where the surrogate had been checked against full runs. The rule for widening it was committed before these runs ([09_DECISION_RANGE_RULE.md](09_DECISION_RANGE_RULE.md)): an end joins the trained range only if, at both of its check rates, the surrogate P50 is within its published error of the full runs. The chart stays tied to the phase 6 30-year temperature; and whatever the result, every spacing on it still assumes a connected stimulated network like today's."""),
("code", DECN),
("md", """## 7 · Published numbers

The case page, the FAQ, the guide and the session report quote the numbers below; the notebook stops if a re-run moves any of them by more than 2 %."""),
("code", NOW + "\n" + WEB + "\nprint(json.dumps(now, indent=1))"),
("code", CHECK),
("md", """**Limits.** The mixed temperature is a model quantity: no well measures it. The spacing of the flowing fractures (1/P32 of the stimulated network, times 0.5 to 2) sets how early the water cools and is not measured directly. The 5 % times of the water at 20 kg/s fall within the first months, where the 35 m cells and the first time steps are coarse. The transport aperture changes porosity only. The apertures are fitted to one 30-day test. The decision chart is a surrogate of a single-continuum proxy and was not re-tied. Everything modelled is simulated."""),
])

if __name__ == "__main__":
    import json
    import pathlib
    import sys

    if "--publish" in sys.argv:
        ns = {"display": lambda *a, **k: None}
        quiet = lambda s: s.replace("print(", "(lambda *a, **k: None)(")  # noqa: E731
        for part in (SETUP9, VALID, TABLE, SCORE, PRESS, DECN, NOW):
            exec(quiet(part), ns)
        pathlib.Path("results/published_dual.json").write_text(json.dumps({"nb9": ns["now"]}, indent=1))
        print("wrote results/published_dual.json")
        sys.exit(0)
    p = pathlib.Path("results/published_dual.json")
    if not p.exists():
        sys.exit("results/published_dual.json missing (run with --publish first)")
    pub = json.loads(p.read_text())
    for c in nb9.cells:
        c.source = c.source.replace("PUBLISHED_NB9", repr(pub["nb9"]))
    nbf.write(nb9, "09_dual_continuum.ipynb")
    print("wrote 09_dual_continuum.ipynb")
