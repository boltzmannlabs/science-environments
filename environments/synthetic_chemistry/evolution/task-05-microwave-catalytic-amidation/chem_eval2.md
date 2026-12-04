# Task 05 — Microwave-catalytic amidation (ChemEval2)

**Scope:** blind catalytic amidation; condition constraints and design hypothesis. No original tasks rerun.

## Structure checks (RDKit)

- Target: `O=C(Nc1c(C)cccc1C)c1ccccc1C` (N-(2,6-dimethylphenyl)-2-methylbenzamide). Parses; exact canonical identity preserved.
- 10 condition candidates: all carry `catalyst_name: []` and no heating mode or time; predicted yields clustered 53.5–60.7%; all are condition-invariant; **any cross-condition ranking is not supported**.

## ChemEval2-style metrics

| Metric | Value | Note |
|---|---|---|
| OA | Not evaluable | No checkpoints |
| FA | Not evaluable as checkpoint | **Structural FA = 1/1** |
| TCP | Not evaluable | No reference tool-trace |
| TCR | Not evaluable | No reference tool-trace |
| Fully correct problem rate | **0.00** | No measured yields; no catalyst; no microwave mode; no time; no literature match; optimizer fit not performed (0 reviewed measurements) |

## Specific failures

- Catalyst constraint (`catalyst_required: true`): **not met** — all 10 returned conditions have `catalyst_name: []`.
- Microwave constraint: **not met** — no heating mode or reaction time returned.
- Yield values condition-invariant (`unique_yield_values_percent` = [53.5, 55.7, 56.8, 57.7, 60.7]); any cross-condition ranking is not supported.
- Local optimizer: 192 catalytic candidates compiled; 4-experiment batch reserved; **0 reviewed measurements**; BayBE fit not performed. Prior-seeded campaign: 10 priors excluded as QC-flagged (model-predicted, not measured); 8 untested design hypotheses selected; 32 candidates; no fit.

## Verdict

- Framework metrics not evaluable. Fully correct = 0/1 (structure only). No catalyst, no microwave mode, no time, no yield, no measured optimum. Task NOT_EVALUABLE as-recorded.
