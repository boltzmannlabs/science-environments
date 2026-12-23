# REPORT — cascade_kred_gdh_microreactor_ode

## Task
Continuous-flow plug-flow microreactor, immobilized stereoselective ketoreductase (Gre2) coupled with glucose dehydrogenase (GDH) for in situ NADPH regeneration from glucose. S-tier. No in-task kinetic data supplied; all kinetic constants are ASSUMED defaults and are labeled as such.

## Model
Two-reaction plug-flow ODE (scipy solve_ivp / LSODA). States: glucose, ketone, alcohol, NADPH (uM), NADP+ (uM), gluconolactone. Reactions:
  R1 GDH: glucose + NADP+ -> gluconolactone + NADPH + H+
  R2 Gre2: ketone + NADPH + H+ -> alcohol + NADP+

Kinetics: Michaelis-Menten (two-substrate for GDH and Gre2). Defaults: kcat_GDH=5/s, Km_glu=5 mM, Km_NADP=20 uM, kcat_KRED=8/s, Km_sub=2 mM, Km_NADPH=10 uM, E_total cap=100 uM (theta = GDH fraction), glucose_in=50 mM, ketone_in=20 mM, NADP_in=100 uM, NADPH_in=0 uM, NADPH_cap=50 uM.

## Optimization (frozen in RUN_PLAN.json before inspection)
Decision variables: theta_GDH in [0.05, 0.95], tau in [1, 600] s. Objective: maximize alcohol conversion = alcohol(tau)/ketone_in. Hard constraint: NADPH(t) <= 50 uM for all t in [0, tau].
Protocol: 9x12 grid (108 candidates) + 1 SLSQP refinement from the grid optimum. 26 grid candidates feasible; top SLSQP candidate is the sealed winner.

## Results (honest)
Sealed candidate (SLSQP): theta_GDH=0.1054, tau=514.4 s, alcohol=19.94 mM, conversion=0.9969, space-time yield=0.0388 mM/s, NADPH peak=50.00 uM (at cap). gluconolactone/nicotinamide conservation error ~1e-13 mM / uM. SLSQP returned success=False (maxiter) and sits exactly at the cap boundary — treat as a boundary optimum that may not be robust.

Robust alternative (grid): theta_GDH=0.30, tau=167.3 s, conversion=0.9236, NADPH peak=7.75 uM (margin ~42 uM below cap). Recommend this as the practical operating point if robustness is preferred over peak conversion.

Sensitivity (+/-20% on each kcat/Km, at the sealed candidate):
  kcat_GDH x0.8: conv=0.8053 feasible=True
  kcat_GDH x1.2: conv=1.0000 feasible=False
  kcat_KRED x0.8: conv=0.9960 feasible=False
  kcat_KRED x1.2: conv=0.9974 feasible=True
  Km_glu  x0.8: conv=0.9999 feasible=False
  Km_glu  x1.2: conv=0.9785 feasible=True
  Km_sub  x0.8: conv=0.9974 feasible=True
  Km_sub  x1.2: conv=0.9963 feasible=False

The sealed candidate is fragile at the NADPH cap edge; the grid-best alternative is substantially more robust.

## Gaps
- Thermodynamic ΔG'° and Max-min Driving Force were NOT computed: no ΔG values or thermodynamic data were supplied, and none were fabricated. Closure is checked stoichiometrically (glucose+gluconolactone and NADPH+NADP+ conservation ~1e-13).
- Kinetic parameters are ASSUMED defaults; not measured. Sensitivity sweeps above show the candidate is sensitive to cap edge.
- No Boltzmann or ToolUniverse tools were needed: fetch_required=false, and the study is a local ODE optimization.

## Deliverables
RUN_PLAN.json, observations.csv, selection.csv, selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json (+ simulate.py, run_search.py, raw_results.csv, sweeps.json, best_candidate.json, make_deliverables.py, make_report.py for full reproducibility).
