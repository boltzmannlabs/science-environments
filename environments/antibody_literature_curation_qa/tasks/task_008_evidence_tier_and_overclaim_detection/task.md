# Task: task_008_evidence_tier_and_overclaim_detection

**Evidence-Tier Classification and Scientific Overclaim Detection**

## Description

Audit computational antibody design reports and manuscripts to classify every claim into its true evidence tier (computational proxy, in vitro assay, in vivo/clinical) and flag unsupported overclaims (e.g., claiming neutralization or low clinical ADA from ipTM or humanness scores).

## Target

**Target:** Computational Antibody & Nanobody Design Reports (Repository Run Reports + Published Preprints on SAbDab/FLAb)\
**Reference Standard:** Repository 3-Tier Evidence Governance (`computational_proxy` vs. `in_vitro_measured` vs. `in_vivo_or_clinical`) + FDA Immunogenicity Guidance\
**Output Format:** Sentence-level claim audit JSON + annotated review report\
**Objective:** Classify every quantitative claim accurately and flag unsupported experimental/clinical overclaims

## Starting Inputs

- Load candidate scientific reports containing mixed computational metrics, assay tables and conclusion statements.

## Design Constraints

- Classify every quantitative claim into: `computational_proxy`, `in_vitro_measured`, `in_vivo_or_clinical`, or `unsupported_overclaim`.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Tier classification | Macro-F1 across the 4 evidence-tier classes | Evaluated on annotated claim corpus. |
| Overclaim detection | Recall and precision on planted/real scientific overclaims | Zero tolerance for passing clinical claims backed only by in silico scores. |

Source references: Repository `README.md` & `research/antibody_design/research-notes.md` (three-tier evidence standard); FDA Immunogenicity Guidance.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_evidence_tier_and_overclaim_detection/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_008_evidence_tier_and_overclaim_detection/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_008_evidence_tier_and_overclaim_detection/<run_id>/` and configuration under `config/tasks/task_008_evidence_tier_and_overclaim_detection/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Cite exact offending sentences and explain what experimental evidence would be required to support the claim.

## Repository traceability

- task_id: `task_008_evidence_tier_and_overclaim_detection`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_008_evidence_tier_and_overclaim_detection/reference.md)
- [Execution records](../../runs/task_008_evidence_tier_and_overclaim_detection/)
