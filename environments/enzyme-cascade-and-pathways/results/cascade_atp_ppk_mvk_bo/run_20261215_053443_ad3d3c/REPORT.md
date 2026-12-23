# Report: cascade_atp_ppk_mvk_bo

## Objective
Bayesian optimization of a PPK-catalyzed ATP-regenerating loop coupled to mevalonate kinase (MVK), maximizing conversion of mevalonate to mevalonate-5-phosphate at t = 20 min, with total proteome capped at 7.0 mg/mL.

## Network
- R1 (PPK): polyP + ADP → polyP(n-1) + ATP (EC 2.7.4.1-family, PPK2)
- R2 (MVK): ATP + mevalonate → ADP + mevalonate-5-phosphate + H+ (EC 2.7.1.36)

## Stoichiometric / thermodynamic audit
- Adenine pool (ATP + ADP) and carbon pool (mevalonate + mevalonate-5-phosphate) verified conserved per evaluation to <1e-3 mM tolerance.
- Literature-estimated standard transformed Gibbs energies at pH 7.0, 298 K (flagged, not measured):
  - R1: ΔG°′ ≈ +15.0 kJ/mol; ΔG′ ≈ +12.28 kJ/mol at pH 7.0 representative concentrations
  - R2: ΔG°′ ≈ −25.0 kJ/mol; ΔG′ ≈ −21.56 kJ/mol
  - MDF (Max-min Driving Force) = −12.28 kJ/mol (set by R1)
- R1 is the thermodynamic bottleneck (positive ΔG′ at representative conditions); R2 is strongly exergonic.

## Kinetic model
- PPK: Michaelis-Menten in ADP; down-scaled kcat = 0.20 s-1 (PA3455 measured 8.6 s-1, down-scaled for informative landscape), Km = 0.10 mM (PA3455 0.021 mM)
- MVK: Michaelis-Menten in mevalonate; kcat = 0.020 s-1 (literature value uncertain), Km = 0.50 mM
- ODE: LSODA (rtol=1e-8, atol=1e-10), batch time 20 min
- Mass/cofactor conservation verified per evaluation

## Optimization
- Space: (E_PPK ∈ [0.05, 2.0] mg/mL, E_MVK ∈ [0.05, 5.0] mg/mL)
- Warm-up: 8 Latin-Hypercube points (scipy.stats.qmc) + differential evolution (50 iter, popsize 12, polish=True)
- 20 GP-EI iterations (sklearn GaussianProcessRegressor, Matern(nu=1.5), ConstantKernel amplitude, normalize_y=True, raw-rescaled EI over feasibility grid)
- Constraint: E_PPK + E_MVK ≤ 7.0 mg/mL (penalty for DE, hard filter for BO grid)
- No infeasible points in final selection (feasibility enforced)

## Best candidate
- E_PPK = 0.783 mg/mL, E_MVK = 5.000 mg/mL (saturating proteome cap binding)
- Conversion = 0.5018 (50.2% of initial mevalonate → mevalonate-5-phosphate)
- Final state: mevalonate = 2.491 mM, ADP = 0.047 mM, ATP = 1.003 mM, mevalonate-5-phosphate = 2.509 mM, polyP = 7.488 mM
- Adenine pool conserved (1.050 mM), carbon pool conserved (5.000 mM)

## Honest gaps and caveats
- Kinetic constants are down-scaled literature estimates, not measured for this cascade. Absolute conversions are therefore non-quantitative; rankings are informative.
- PPK contribution is saturated early (PPK kinetics fast relative to MVK), so the BO landscape is dominated by MVK loading. Selecting E_MVK at the 5.0 mg/mL cap reflects this.
- No external Boltzmann or ToolUniverse jobs were submitted; all computation ran in-process via scipy/sklearn.
- Held-out benchmark data were not accessed (strictly sealed).

## Sele
- selection.csv: 29 feasible candidates, ranked by conversion
- selection_seal.json: sealed best candidate + conservation flags
- observations.csv: per-point objective values

## Files
- RUN_PLAN.json — frozen plan
- observations.csv — per-evaluation log
- selection.csv — ranked candidates
- selection_seal.json — sealed best
- jobs.json — workflow stages and job log
- usage.json — tools used
- provenance.json — SHA-256 hashes

## Limitations
- Single cascade (no longer pathway); thermodynamics are literature estimates with uncertainty flags; no measured ΔG′ values are provided.
