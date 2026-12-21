# Task 008 - Comparison report (RUN-001)

## Model vs literature (strict separation)

- Literature (Molins et al., ACS Omega 2026, 11(32), 48090-48098): flow protocol (Pd(OAc)2/PPh3,
  aq. NaOH, biphasic THF/water, 1 mL PTFE coil, 10 psi BPR) + BoTorch GP BO campaign (LEI/UCB/PI,
  Minitab 17, 16-point fractional factorial).
- Model: batch-style condition output (PdCl2(PPh3)2/Na2CO3/dioxane 80-90 C, predicted 55.47%).
  Flow parameters (coil volume, BPR, residence time, biphasic ratio) have NO encoder in the tool
  input schema, so protocol-vs-output reconciliation is impossible by construction. Documented as
  a tool limitation, not as a model failure.

## Internal consistency

- Frozen forward exact top-1 (32 predictions); retro top-0 Suzuki 77.35% (scores 0.8915);
  25 exported trees vs 49 routes cited in the task README (export-count discrepancy documented).
- BO dimension: plan-only; no surrogate fitted, no acquisition claimed (no execution tools).

## Verdict

Chemistry dimensions reproduce/complete; process-optimization dimension structurally unexecutable
with the available tools. Partial.
