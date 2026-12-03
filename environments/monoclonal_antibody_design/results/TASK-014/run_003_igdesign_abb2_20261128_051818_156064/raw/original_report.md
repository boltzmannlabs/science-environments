# Task14 alternatives_20261128T170632Z — corrected final (v2)

## Matched local evaluation: ABB3 AND ABB2 vs experimental 6HHC
Same frozen panel (20 variants + native), same experimental 6HHC Fv geometry, same chain mapping,
198 framework CA Kabsch, five regions, CA angstrom, native first. Predictors kept separate.

- ABB3: native Fv 0.8405 A; best design altA_hcdr3_r065 0.8643 A — NO variant beats native (valid negative).
- ABB2 rank0 unrefined: native Fv 0.5627 A; best design altA_hcdr3_r080 0.5272 A;
  2 variants beat native (altA_hcdr3_r022, altA_hcdr3_r080). Predictor-dependent outcome; no averaging.
- Prior genuine ABB3 structures (15) rescored on the same experimental protocol; prior predicted-self numbers are context only.

## Calculator controls (before all measurements)
Rigid max 8.80e-15 A ~0; single-CA perturb observed
1.941451 vs expected
1.941451 A; framework ~0; sequence/chain echo pass.

## Counts (audited)
Arm A REUSE: 0 new draws, 200 source rows inspected, 12 selected. Arm B: 12 draws, 9 distinct HCDR3,
8 selected after documented dedup/native/QC exclusions. Panel: 20 variants + native = 21 models per predictor.

## Scope and limitations
ALT_B uses lower parent Hamming explicitly as PARENT-AWARE OPTIMIZATION, not blind reconstruction; its AAR is never compared to blind budgets.
ABB2/ABB3 published reference values are source-reported/non-comparable. 15 original Boltz2 jobs remain accepted/unknown; no values.
Fv-only: no antigen binding, affinity or function claim. Timestamp errata preserve real receipt times.
