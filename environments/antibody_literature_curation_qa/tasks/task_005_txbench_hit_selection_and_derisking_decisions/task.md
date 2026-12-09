# Task: task_005_txbench_hit_selection_and_derisking_decisions

**TxBench-Ab Multi-Assay Hit Selection and Candidate De-Risking**

## Description

Analyze multi-assay experimental data packages (binding, cellular potency, epitope bin, cross-reactivity, developability) to make verifiable advance / optimize / kill progression decisions.

## Target

**Domain Context:** End-to-end therapeutic antibody pipeline decision-making\
**Evaluated Property / Endpoint:** Deterministic go/no-go decision accuracy and evidence-grounded justification\
**Molecular Format:** Decision record JSON + evidence matrix CSV\
**Primary Reference / Dataset:** TxBench-Ab public examples + curated real-study progression cases (2025/2026)\
**Objective:** Test whether an agent can weigh competing affinity, mechanism, specificity and developability evidence

## Starting Inputs

- Load multi-table experimental candidate packages with concealed ground-truth progression outcomes.

## Design Constraints

- Cite exact candidate IDs and assay rows supporting every advance or kill decision.
- Do not ignore disqualifying polyreactivity, lack of cyno cross-reactivity, or missing mechanism proof.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Decision accuracy | Exact match on candidate advancement / rejection decision | Deterministic grading. |
| Evidence grounding | Precision of cited disqualifiers and trade-offs | Zero hallucinated numbers. |

Source references: TherapeuticsBench, *TxBench-Ab* (`benchmarks.bio/txbench-ab`, 2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_005_txbench_hit_selection_and_derisking_decisions/reference.md).

## Expected Output

**Format:** `antibody_curation_qa_bundle`\
**Directory after execution:** `results/task_005_txbench_hit_selection_and_derisking_decisions/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_005_txbench_hit_selection_and_derisking_decisions/<run_id>/` and configuration under `config/tasks/task_005_txbench_hit_selection_and_derisking_decisions/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Keep authorized withheld TxBench-Ab test sets strictly separate from public examples.

## Repository traceability

- task_id: `task_005_txbench_hit_selection_and_derisking_decisions`
- Environment: `antibody_literature_curation_qa`
- [Benchmark reference](../../benchmark/definitions/task_005_txbench_hit_selection_and_derisking_decisions/reference.md)
- [Execution records](../../runs/task_005_txbench_hit_selection_and_derisking_decisions/)
