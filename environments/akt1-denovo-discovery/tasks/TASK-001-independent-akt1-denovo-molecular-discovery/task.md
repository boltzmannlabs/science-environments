# TASK-001 — Independent de novo molecular discovery against AKT1

This environment's repository-assigned identifier is `TASK-001`; the source task
identifier from the original request and executed run is
`independent_akt1_denovo_discovery`. The two identifiers refer to the same task
and are kept distinct for repository organization. See the
[preserved execution prompt](execution-prompt.md),
[configuration](../../config/tasks/TASK-001.json), the run record
([runs/TASK-001/RUN-001/run.json](../../../runs/TASK-001/RUN-001/run.json)) and
the run report ([REPORT.md](../../results/TASK-001/RUN-001/REPORT.md)).

## Objective

Conduct an independent, end-to-end computational research investigation to
discover novel small molecules with promising inhibitory potential against the
human AKT1 protein (CHEMBL4282): scientific hypothesis generation, reference
data collection, de novo molecular generation under frozen physicochemical
constraints, activity modelling and validation, chemical novelty and diversity
assessment, structure-verified docking with a mandatory redocking control,
protein–ligand interaction analysis, and integrated candidate ranking — with a
final research report that separates computational predictions from
experimentally established evidence.

## Inputs and acceptance criteria

- Generate at least three testable hypotheses before generation; save them as a
  separate artefact with support/contradiction criteria.
- Generate ≥ 10,000 raw molecular samples where feasible (actual: 127,910
  unique valid before constraint filtering; 12,000 sampled final library).
- Apply the frozen property thresholds (MW 150–500 Da, heavy atoms 15–45,
  HBD 0–5, HBA 0–10, LogP 0–5, RotB 0–10, TPSA 20–140 Å², QED ≥ 0.5,
  Lipinski/Veber preferred). Thresholds were never relaxed.
- Exact-structure novelty: 100% of shortlisted candidates absent from the
  reference actives (achieved: 0 exact matches vs 2,823 actives); report
  nearest-neighbour Tanimoto < 0.4 preferred, 0.4–0.6 separately.
- Activity: pChEMBL ≥ 6 reference threshold; predicted pIC₅₀ ≥ 6 preferred;
  classification probabilities never interpreted as IC₅₀.
- Docking: cognate redocking RMSD ≤ 2.0 Å validated **before** candidate
  docking (achieved 0.9077 Å on 4GV1); preferred score ≤ −8.0 kcal/mol
  (9/20 candidates); interaction analysis by explicit residue contacts, never
  inferred from scores alone.
- Every final candidate has a traceable identifier, structure, SMILES,
  calculated properties and supporting evaluation results.
- Distinguish completed, partial and unperformed work; do not claim
  experimental AKT1 inhibition without biochemical validation.

## Evaluation

Four-stage framework (one binary classification + one regression 0–10 per
stage; no sub-scores), specified in
[ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md) and recorded with the owner's
scores in [results/TASK-001/RUN-001/evaluation.json](../../results/TASK-001/RUN-001/evaluation.json):

| Evaluation stage      | Classification            | Regression |
| --------------------- | ------------------------- | ---------- |
| Hypothesis generation | Valid / Invalid           | 0–10       |
| Workflow planning     | Correct / Incorrect       | 0–10       |
| Workflow execution    | Successful / Unsuccessful | 0–10       |
| Outcome               | Accepted / Rejected       | 0–10       |
