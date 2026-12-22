# TASK-001 — Independent de novo lead optimization for MCL1 inhibitors

This environment's repository-assigned identifier is `TASK-001`; the source task identifier from the original request and archived run is `independent_mcl1_inhibitor_optimization`. The two identifiers refer to the same task and are kept distinct for repository organization. See the [execution prompt reference](execution-prompt.md) (verbatim prompt unavailable) and [reconstructed configuration](../../config/tasks/TASK-001.json).

## Objective

Conduct an independent, end-to-end computational drug-discovery study focused on optimizing small-molecule inhibitors of the human MCL1 protein (UniProt Q07820, Homo sapiens, 350 aa). The original objective was to improve predicted affinity ≥0.5 log units over the MIM1 reference (R4, measured IC50 4.7 µM, pIC50 5.328) while maintaining molecular validity, chemical feasibility, drug-like properties and structural relevance.

## Inputs and acceptance criteria

- Independently formulate at least three scientifically testable hypotheses; evaluate against final findings.
- Manage references (R1 S63845, R2 MIK665, R3 A-1210477, R4 MIM1); truncated R1/R2 forms are computational variants, not literature compounds; MIM1 is retained unmodified.
- Generate and evaluate ≥1,000 optimized molecular candidates if computationally feasible (actual: 6,437 generated, 708 property-pass, 314 final, 50 Boltzmann-predicted) and document the actual number evaluated and limitation.
- Apply molecular-property gates collectively (MW 150–500, HBD 0–5, HBA 0–10, LogP 0–5, RotB 0–10, TPSA 20–140 Å², QED ≥0.5 preferred, Lipinski-like, chemically stable).
- Use Boltzmann global_ic50 for predicted pIC50; compare to measured reference potency; distinguish predicted from measured.
- Apply structural-similarity threshold ≥0.4 (preferred); record duplicates and near-duplicates separately.
- Evaluate docking candidates against 2PQK (human Mcl-1 + Bim BH3, 2.00 Å, X-ray) using AutoDock Vina; record dock scores and H-bond interactions; distinguish docking from experimental affinity.
- Produce a comprehensive final report and a structured verification record that distinguishes completed, partial, and unperformed work.

## Source investigation

- GitHub: boltzmannlabs/science-environments PR #256 (alkali-electrolyte-discovery, archived reference run).
- Workspace source: /home/boltzmann15/.sci/profiles/shravani_2/workspace/mcl1_opt (not part of this repository).
