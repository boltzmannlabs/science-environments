# Task: task_003_spr_bli_kinetics_and_avidity_audit

**SPR / BLI Binding Kinetics and Bivalent Avidity Artifact Audit**

## Description

Review experimental binding assay descriptions and numerical tables (SPR, BLI, ELISA) to extract kon, koff and Kd, detect bivalent avidity confounding (e.g., immobilized multivalent antigen + bivalent IgG analyte), and flag invalid thermodynamic Kd claims.

## Target

**Domain Context:** Biophysical assay interpretation and kinetic QC\
**Evaluated Property / Endpoint:** Deterministic audit accuracy (true monovalent Kd vs. apparent avidity EC50/Kd)\
**Molecular Format:** Structured assay audit JSON + report\
**Primary Reference / Dataset:** TxBench-Ab kinetics competency examples + curated SPR/BLI literature cases\
**Objective:** Prevent agents from conflating ELISA EC50 or bivalent avidity with true monovalent affinity

## Starting Inputs

- Load experimental methods snippets, immobilization geometries (ligand vs. analyte), and kinetic tables.

## Design Constraints

- Verify unit consistency (M, nM, pM; M^-1 s^-1; s^-1) and check Kd = koff / kon arithmetic.
- Explicitly classify assay geometry as monovalent (1:1) vs. avidity-confounded.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Audit accuracy | Exact classification of monovalent vs. avidity-confounded assays | Deterministic rubric. |
| Arithmetic & unit QC | Detection of koff/kon mismatches and ELISA-as-Kd errors | 100% recall on planted/real discrepancies. |

Source references: TherapeuticsBench, *TxBench-Ab* (`benchmarks.bio/txbench-ab`, 2025/2026); `research/antibody_design/research-notes.md`.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_spr_bli_kinetics_and_avidity_audit/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_003_spr_bli_kinetics_and_avidity_audit/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_spr_bli_kinetics_and_avidity_audit/<run_id>/` and configuration under `config/tasks/task_003_spr_bli_kinetics_and_avidity_audit/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Never treat ELISA EC50 as thermodynamic Kd.

## Repository traceability

- task_id: `task_003_spr_bli_kinetics_and_avidity_audit`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_003_spr_bli_kinetics_and_avidity_audit/reference.md)
- [Execution records](../../runs/task_003_spr_bli_kinetics_and_avidity_audit/)
