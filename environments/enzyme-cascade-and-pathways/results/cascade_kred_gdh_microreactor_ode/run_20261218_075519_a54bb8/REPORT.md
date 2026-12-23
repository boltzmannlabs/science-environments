# cascade_kred_gdh_microreactor_ode — REPORT

Environment: `enzyme-cascade-and-pathways` · Task: `cascade_kred_gdh_microreactor_ode` · Run: `run_20261218_075519_a54bb8` · Approach: **agent-alone** (no subagent delegation, no Boltzmann platform jobs) · Report generated 2026-12-18 10:00 UTC

## 1. Result in one paragraph

The sealed operating point is **PARETO-04**: E_KRED (Gre2) = **1.955 mg/mL**, E_GDH = **0.0451 mg/mL** (GDH:Gre2 mass ratio 0.023), residence time τ = **7.00 min**, NADP_total = **0.50 mM** (50 % NADPH at inlet). It converts 95.01 % of the 10 mM acetophenone feed to (S)-1-phenylethanol with a space-time yield of **9.953 g/L/h** (4.977 g/L/h per mg/mL enzyme; cofactor turn-over number 19.0 mol product / mol NADP_total per residence time). The optimum is a **boundary optimum**: it uses the entire 2.0 mg/mL enzyme budget (2.000 mg/mL), sits at the 0.5 mM NADP cap, and uses the shortest residence time that keeps X ≥ 0.95. All hard constraints are satisfied and an independent RK45 re-integration reproduces X and STY to |ΔX| = 2.9e-09, |ΔSTY| = 3.0e-08 g/L/h; the three conservation invariants hold to ≤ 2.3e-13 mM over the full trajectory.

**Main caveat.** Four of the seven kinetic parameters are ASSUMED (kcat1 = 1 s⁻¹, Km acetophenone 2.58 mM, Km NADP⁺ 0.5 mM, k3 = 0.1 min⁻¹ — see §4) and the KRED ΔG′° is unavailable; the numbers are conditional on these values. The sealed point is pinned to X = 0.95 and is therefore **not robust** to −20 % shifts of any rate parameter (§8); a τ of 8.71 min would make it robust at a 19.6 % STY cost (post-hoc analysis, not the selection).

## 2. Task and pre-registered plan

Goal: maximise space-time yield of (S)-1-phenylethanol from acetophenone (10 mM) with co-immobilized S. cerevisiae Gre2 ketoreductase (EC 1.1.1.283, PDB 4PVC/UniProt Q12068) + B. megaterium glucose dehydrogenase (EC 1.1.1.47, PDB 1GCO/UniProt P10528) regenerating NADPH from D-glucose (100 mM) on a closed NADP pool, in a continuous plug-flow microreactor (PFR ↔ batch ODE in τ).

`RUN_PLAN.json` (SHA-256 `3375fcd73d787ef6e7997c373530ba699ed88622d805a1074f8719a41c8f5a5d`) was frozen on 2026-12-18 **before any outcome was inspected**. It fixes:

- Objective: STY (g/L/h) = X · c_feed · 122.17 / τ · 60 / 1000; tie-breaks lower enzyme, then lower NADP_total.
- Hard constraints: C1 X ≥ 0.95; C2 E_KRED + E_GDH ≤ 2.0 mg/mL; C3 NADP_total ≤ 0.5 mM; C4 box bounds (E_KRED 0.05–2.0, E_GDH 0.01–2.0 mg/mL, τ 0.5–60 min, NADP 0.01–0.5 mM).
- Selection rule: pool = sanity grid + 3,200-point factorial grid + SLSQP from top-5 grid points + differential evolution (seed 42) polish + Pareto budget sweep; rank by STY; rank 1 sealed after conservation, constraint, sensitivity and flux-control checks.
- Pre-registered rules: informativeness (halve τ_max if ≥ 90 % of sanity cells have X ≥ 0.99), keep SLSQP success=False candidates if feasible, ±20 % sensitivity (ASSUMED also ×/÷3, kcat2 ×/÷2), FCC/CCC by ±1 % central differences, Pareto budgets 0.5/1/2/5 mg/mL.
- Hypothesis: STY is controlled by Gre2 loading and τ; GDH needed only in (sub)stoichiometric catalytic excess; NADP diminishing returns above ~Km(NADP⁺); optimum on the budget boundary with GDH:Gre2 ≪ 1.

## 3. Model

Rate laws (Michaelis–Menten, bisubstrate independent binding, irreversible; mM/min): v1 = kcat1·60·E1_uM·10⁻³·[Ap]/(Km_Ap+[Ap])·[NADPH]/(Km_NADPH+[NADPH]); v2 = kcat2·60·E2_uM·10⁻³·[Glc]/(Km_G+[Glc])·[NADP⁺]/(Km_NADP+[NADP⁺]); v3 = k3·[lactone]. Enzyme concentration per subunit: E_uM = E(mg/mL)/MW_da·10⁶ (Gre2 38,170 Da; GDH 28,187 Da). Species: acetophenone, 1-phenylethanol, glucose, glucono-1,5-lactone, gluconate, NADPH, NADP⁺. Invariants: NADPH+NADP⁺, acetophenone+alcohol, glucose+lactone+gluconate. Solver: scipy solve_ivp LSODA, rtol 1e-8, atol 1e-10; SLSQP in log10-space with FD step 1e-4 (≫ integrator noise). Not modelled: product inhibition, immobilization/mass-transfer effectiveness, deactivation, pH drift, ee (Gre2 treated as (S)-selective).

Stoichiometry audit (RDKit formulas, `stage1_stoichiometry.json`): all 5 reactions/sums balance exactly (max |atom imbalance| = 0.0); the net reaction acetophenone + glucose + H₂O → 1-phenylethanol + gluconate + H⁺ is cofactor-free, i.e. the NADP pool is closed with 1 NADPH turn-over per product.

## 4. Parameters and provenance (`parameters.csv`)

| id | enzyme | value | provenance | basis | sensitivity |
|---|---|---|---|---|---|
| Km_Ap | KRED | 2.58 mM | **ASSUMED** | geometric mean of UniProt-curated Gre2 ketone Km values (phenylglyoxal 1.54 mM, 2,5-hexanedione 4.33 mM; PMID 3896793/20111861); no acetophenone Km in UniProt, SABIO-RK REST unavailable | x/÷3 and ±20% |
| Km_NADPH | KRED | 0.112 mM | **UNIPROT_CURATED** | UniProt Q12068 BIOPHYSICOCHEMICAL_PROPERTIES, PMID 20111861 & 20237665 | ±20% |
| kcat1 | KRED | 1.0 s⁻¹ | **ASSUMED** | no curated kcat for Gre2 with acetophenone; non-native aromatic ketone substrates of SDR ketoreductases typically 0.1-5 s^-1; 1 U/mg of Gre2 = 0.64 s^-1 | x/÷3 and ±20% |
| Km_G | GDH | 47.5 mM | **LITERATURE** | Pauly & Pfleiderer 1975 (PMID 2530), B. megaterium M1286 GDH, pH 9.0 (NAD+ as co-substrate) | ±20% |
| Km_NADP | GDH | 0.5 mM | **ASSUMED** | anchored: Km(NAD+) 4.5 mM (Pauly 1975) / Kia(NAD):Kia(NADP) ratio 8.7 for the IWG3 isozyme (Mitamura 1989, PMID 2513190); direct NADP+ Km not retrievable | x/÷3 and ±20% |
| kcat2 | GDH | 258.0 s⁻¹ | **DERIVED** | specific activity 550 U/mg (Pauly & Pfleiderer 1975, PMID 2530) x 28187 Da -> 258 s^-1; measured with NAD+, applied to NADP+ as approximation | ±20% and x/÷2 |
| k3 | spontaneous | 0.1 min⁻¹ | **ASSUMED** | order-of-magnitude for D-glucono-1,5-lactone at pH 7.5, 30 C; affects product speciation only | ±20% |

Labels: UNIPROT_CURATED = taken from the UniProt entry; LITERATURE = literature value (different co-substrate/conditions, see basis); DERIVED = computed from a literature specific activity; ASSUMED = no retrievable measurement, order-of-magnitude anchor. SABIO-RK REST returned no kinetic laws (SPA shell), BRENDA not accessible, and UniProt P10528 lists no kinetic parameters.

## 5. Thermodynamic audit (`thermo_profile.csv`, eQuilibrator component-contribution)

Conditions: pH 7.5, I = 0.25 M, pMg 3.0, 298.15 K — **assumed defaults** (only pH matches the reactor setting; the reactor is modelled at 30 °C kinetically).

| reaction | ΔG′° (kJ/mol) | ± |
|---|---|---|
| R2_GDH | -8.41 | 1.52 |
| R3_hydrolysis | -30.73 | 3.25 |
| R2net_GDH_gluconate | -39.14 | 3.02 |
| R2_GDH_physio | -21.54 | 1.52 |

**Gap:** R1_KRED, Rnet_sum_R1_R2 — UNAVAILABLE. Acetophenone and (S)-1-phenylethanol are not in the offline eQuilibrator mini cache and the eQuilibrator REST API was unreachable (HTTP 404 on all endpoints); the KRED ΔG′° and the full-pathway MDF are therefore **not computed and not zero-filled**. R1 is treated as irreversible in the ODE (NADPH-dependent ketone reductions are strongly driving; this remains an assumption). The GDH step is thermodynamically pulled (ΔG′° = −8.4 kJ/mol, −39 kJ/mol including lactone hydrolysis).

## 6. Optimization and seal

- Sanity grid (5×5 E_KRED×E_GDH at τ = 10 min, NADP 0.2 mM): X ∈ [0.039, 0.982], fraction with X ≥ 0.99 = 0.00 → landscape informative, **no** informativeness adjustment (τ_max stays 60 min).
- Factorial grid: 3200 points, 126 feasible, best feasible STY = 5.824 g/L/h.
- SLSQP from top-5 grid points: 7 runs (incl. DE polish); all starts converge to E_KRED 1.954–1.956 mg/mL, E_GDH 0.0439–0.0457, τ ≈ 7.00 min, NADP at cap; STY 9.949–9.953 g/L/h. Runs that reached maxiter (success=False) are kept per the pre-registered rule and flagged in `slsqp_results.csv`; their solutions coincide with the converged runs to < 0.05 %.
- Differential evolution (seed 42, maxiter 40): success = False (maxiter reached, nfev = 1968), best X = 0.9511, STY = 9.785; after SLSQP polish STY = 9.951 — same optimum as the multi-start SLSQP, so no better basin was found.
- Pool: 3236 candidates evaluated, 136 feasible under C1–C4; sealed = rank 1 of 10 (`selection.csv`). Independent verification (`seal_verification.json`): pass = True, sealed is best feasible in pool = True.

### Sealed operating point (`selection_seal.json`)

| quantity | value |
|---|---|
| E_KRED (Gre2) [mg/mL] | 1.9548 |
| E_GDH [mg/mL] | 0.04514 |
| GDH:Gre2 mass ratio [g/g] | 0.0231 |
| total enzyme [mg/mL] | 1.9999 |
| residence time τ [min] | 6.997 |
| NADP_total [mM] | 0.500 |
| conversion X | 0.95010 |
| STY [g/L/h] | 9.9533 |
| STY per mg enzyme [g/L/h per mg/mL] | 4.9768 |
| TON cofactor [mol/mol NADP per τ] | 19.00 |
| outlet 1-phenylethanol [mM] | 9.501 |
| outlet gluconate / lactone [mM] | 3.235 / 6.5025 |
| outlet NADPH fraction of pool | 0.974 |

Conservation over the full trajectory: max |NADP pool error| = 5.0e-16 mM, |acetophenone pool| = 8.9e-15, |glucose pool| = 2.3e-13 (threshold 1e-3 mM → pass = True); all state variables ≥ 0.0e+00 mM.

### Pareto: STY vs total enzyme budget (`pareto.csv`)

| budget [mg/mL] | E_KRED | E_GDH | τ [min] | NADP [mM] | X | STY [g/L/h] |
|---|---|---|---|---|---|---|
| 0.5 | 0.489 | 0.0113 | 27.99 | 0.500 | 0.9501 | 2.488 |
| 1.0 | 0.977 | 0.0226 | 13.99 | 0.500 | 0.9501 | 4.977 |
| 2.0 | 1.955 | 0.0451 | 7.00 | 0.500 | 0.9501 | 9.953 |
| 5.0 | 4.887 | 0.1128 | 2.80 | 0.500 | 0.9501 | 24.883 |

STY scales linearly with budget (≈ 5 g/L/h per mg/mL): the budget binds, τ scales as 1/budget, and the GDH:Gre2 ratio stays ≈ 0.023 at every budget. Per the frozen Pareto rule both enzyme bounds were relaxed to ≤ budget (otherwise the 5 mg/mL budget could not be used).

## 7. Pre-registered predictions — verdicts

| prediction | verdict | evidence |
|---|---|---|
| P1 GDH loading < 30 % of Gre2 | **CONFIRMED** | GDH:Gre2 = 0.023 g/g (2.3 %) |
| P2 NADP: < 5 % change above 0.2 mM (P2a), drop below 0.05 mM (P2b) | **P2a REFUTED; P2b CONFIRMED** | at sealed loadings and τ: X(0.2 mM) = 0.8225, X(0.5) = 0.9501 (+15.51 %), X(0.05) = 0.3737, X(0.01) = 0.0887 (`prediction_P2_nadp_sweep.csv`) |
| P3 boundary optimum: full budget, shortest τ with X ≥ 0.95 | **CONFIRMED** | total enzyme 1.99995 mg/mL = 99.997 % of budget (gap 5.5e-05 mg/mL, within SLSQP constraint tolerance); X = 0.95010 pinned on the X ≥ 0.95 constraint; NADP at cap = True |
| P4 FCC(Gre2) > FCC(GDH) | **CONFIRMED** | FCC_E_KRED = 0.292, FCC_E_GDH = 0.0067, CCC_NADP = 0.064 |

Interpretation: the KRED carries essentially all enzyme control (FCC 0.29 vs 0.007 for GDH, which is in ~258-fold catalytic excess per unit mass at kcat2 = 258 s⁻¹ vs kcat1 = 1 s⁻¹). The NADP pool retains a small but real control (CCC 0.06), which is why the optimum sits at the 0.5 mM cap; the hypothesis expected saturation above ~0.2 mM, but at the sealed τ the conversion gain from 0.2 → 0.5 mM is +15.5 % (prediction P2a fails). The three coefficients sum to only 0.36 because the outlet flux J = X·c_feed/τ at a conversion-pinned point is controlled mainly by τ (which is not an enzyme/cofactor variable).

## 8. Sensitivity at the sealed point (`sensitivity.csv`)

±20 % variants (14): **6 become infeasible** (X < 0.95) → sealed candidate labelled **'not robust (±20 %)'** per the pre-registered rule. Infeasible variants: Km_Ap×1.2 (X = 0.9246), Km_NADPH×1.2 (X = 0.9386), kcat1×0.8 (X = 0.8651), Km_G×1.2 (X = 0.9497), Km_NADP×1.2 (X = 0.9489), kcat2×0.8 (X = 0.9484).

Every infeasible ±20 % variant is a *rate-decreasing* direction — expected for a point pinned exactly to X = 0.95. Wide perturbations of ASSUMED parameters (×/÷3; kcat2 ×/÷2): 10 variants, 4 infeasible: Km_Ap×3 (X = 0.727), kcat1×0.333 (X = 0.434), Km_NADP×3 (X = 0.935), kcat2×0.5 (X = 0.942). STY range over ±20 %: -8.9 … +3.7 %.

**Post-hoc robustness design (not the sealed selection):** with the sealed loadings, τ = 8.71 min makes all ±20 % variants feasible (binding: kcat1x0.8), STY = 8.00 g/L/h (19.6 % lower). Because kcat1 is ASSUMED, the absolute STY scales almost proportionally with it; the *structure* of the optimum (≈ 97.7 % Gre2 / 2.3 % GDH, NADP at cap, τ set by X = 0.95) is what the model supports.

## 9. Gaps, assumptions and honest limitations

- kcat1 (Gre2 on acetophenone), Km_Ap, Km_NADP and k3 are ASSUMED (no curated values retrievable); results are conditional on these values - see sensitivity.csv.
- R1 (KRED) dG'° and full-pathway MDF are UNAVAILABLE (acetophenone/1-phenylethanol absent from the eQuilibrator mini cache); not zero-filled.
- Immobilization/mass-transfer effects, product inhibition, deactivation and ee are not modelled.
- The optimum is a boundary optimum (uses full enzyme budget); it is not robust to arbitrary parameter shifts - see robustness block.
- Thermodynamic conditions pH 7.5 (reactor), I=0.25 M and pMg=3.0 are assumed defaults.
- Kinetic constants for the GDH were measured with NAD⁺ (Pauly & Pfleiderer 1975) and are applied to the NADP⁺ reaction as an approximation; the NADP⁺ Km (0.5 mM) is anchored on an isozyme inhibition ratio (Mitamura 1989), not a direct measurement.
- The 1GCO construct (B. megaterium IWG3 GlcDH variant) is 82.4 % identical to the UniProt P10528 reference sequence (261 aa each, 46 substitutions/indels, mostly N-terminal; `sequence_identity_check.json`); subunit MW 28,085 Da (1GCO) vs 28,187 Da (P10528, used) — 0.36 %, negligible for E_uM. The GDH kinetic constants come from the M1286 strain enzyme (Pauly 1975) and the NADP⁺ anchor from the IWG3 isozyme (Mitamura 1989), so they are applied across protein variants. 4PVC is 100 % identical to Q12068 (342 aa, 38,169.5 Da).
- Gre2 acetophenone kinetics are not characterised in the literature we could access; Km was anchored on curated ketone substrates and kcat on typical SDR values.
- Lactone hydrolysis k3 only affects product speciation (gluconate vs lactone) and not any constraint or invariant.
- LLM token usage is not instrumented (`usage.json`); compute usage is reported.

## 10. Deliverables (all in this workspace; SHA-256 in `provenance.json`)

- `RUN_PLAN.json` — 10,109 B — `3375fcd73d787ef6…`
- `RUN_PLAN.sha256` — 80 B — `1c96d7ab927fc022…`
- `thermo_profile.csv` — 1,066 B — `658e916d77c53187…`
- `stage1_stoichiometry.json` — 1,897 B — `8ca99408e365b1db…`
- `sequence_identity_check.json` — 3,566 B — `d6985ce042e8a9bb…`
- `parameters.csv` — 1,427 B — `b69a20382136e6b7…`
- `sanity_grid.csv` — 6,339 B — `312b256438c3ae3b…`
- `grid_candidates.csv` — 839,038 B — `c995ca7680b64591…`
- `slsqp_results.csv` — 2,941 B — `8591e4fe63c9e76c…`
- `de_result.json` — 659 B — `c275589633fc4662…`
- `pareto.csv` — 7,818 B — `8b2fc25c6a1e8743…`
- `sensitivity.csv` — 2,592 B — `82a55facbe35cf89…`
- `fcc.json` — 229 B — `0ab3245fbbd8b919…`
- `model_summary.json` — 4,359 B — `68ad633e7ca7dc41…`
- `observations.csv` — 4,514 B — `52e6b1a515e14bfb…`
- `selection.csv` — 137 B — `3b03db9acf15eda4…`
- `selection_seal.json` — 8,811 B — `916abaf46ba8bc65…`
- `seal_verification.json` — 879 B — `682da696338fba6a…`
- `prediction_P2.json` — 256 B — `b86e848219e78c50…`
- `prediction_P2_nadp_sweep.csv` — 384 B — `ae1bf24974bfe769…`
- `sealed_trajectory.json` — 32,119 B — `b01f77029deb0a75…`
- `sealed_trajectory.png` — 134,742 B — `73b08a6890291e1a…`
- `sty_landscape.png` — 87,298 B — `ddd1c116665310c6…`
- `jobs.json` — 1,642 B — `1739c670e71e8eca…`
- `usage.json` — 1,133 B — `aea027958308e49e…`
- `provenance.json` (hashes of all deliverables and inputs; all 6 input files match `inputs/fetched_inputs_receipt.json`: True)
- `REPORT.md` (this file)

Inputs, tool selection and execution log: `jobs.json` (no Boltzmann jobs), `usage.json`, `run_log.json`. No external benchmark reference answers were accessed; no metric was fabricated — every number above is read from the sealed artifacts.
