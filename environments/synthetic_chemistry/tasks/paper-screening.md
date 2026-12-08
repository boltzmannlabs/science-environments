# Paper screening report — synthetic-chemistry paper-to-task (batch)

Three papers were screened from the PubMed/PMC collection and scored per the `synthetic-chemistry-paper-to-task` skill. All papers were verified via PubMed + PMC full text before scoring. No experimental results were invented; no yields beyond the papers were generated.

| Paper ID | Title (short) | Reaction class | Score | Decision | Main objective | Missing capabilities |
|---|---|---|---:|---|---|---|
| SC-P1 | Collier et al. 2026, J Phys Chem B (Pd/NHC aryl chloride Suzuki, 14-solvent isolated-yield table) | Suzuki–Miyaura | 82 | APPROVED | Product/route validation + solvent-yield-table literature comparison for the 4-chlorotoluene/phenylboronic-acid → 4-phenyltoluene pair | DFT modeling, isolated yields, condition-constrained tools |
| SC-P2 | Molins et al. 2026, ACS Omega (BO-optimized flow Suzuki, sartan intermediate) | Suzuki–Miyaura (flow) | 70 | CONDITIONAL | Product/route validation only (process-BO unenacted) | BO, flow reactor, cost/PMI |
| SC-P3 | Giannakakis et al. 2024, ACS Catal (Pd1@C3N4 SAC in Buchwald–Hartwig) | Buchwald–Hartwig | 72 | APPROVED | Product/route/impurity validation for iodobenzene + morpholine | Heterogeneous-catalyst operation, standardized protocol yields |

## Common tool limitations

- `condition_recommendation` accepts only reactants + product (no solvent/ratio/temperature constraints).
- `impurity_prediction` accepts only reactants + product (no condition/context).
- `forward_reaction` uses `target_mol` (reactants) and does not return condition-dependent yield information.
- `retrosynthesis` returns routes whose step reactants may not match the user's supplied reactants (must be checked per route).
- Model scores are not yields; no model yields should be reported as experimentally measured.

## Non-approved papers (context)

- Delledonne & Blum 2026, Angew Chem (aqueous/micelle Suzuki, mechanistic) — RESEARCH ONLY; imaging-based mechanistic study, not a clean replication benchmark.
- Qiu et al. 2026, J Chem Inf Model (yield prediction under distribution shift) — RESEARCH ONLY; a ML paper, not chemistry-replicable.
- AdW / other Pd-NHC COF papers (40314354, 40711364, 40190186) — not task-worthy in a single-substrate context; kept as literature context only.

## Recommended next papers to prioritize

- Papers with explicit isolated-yield tables and reproducible conditions (like SC-P1) for the reaction classes above.
- Papers with flow / electrochemical / green-solvent operational constraints that ARE encodable as agent-level actions, not industrial optimization.
