# Readiness audit for post-training

Audit date: **4 December 2026**. Baseline:
[`b660436ffc916e2e8d3f89d879c597074834fc7d`](https://github.com/boltzmannlabs/science-environments/tree/b660436ffc916e2e8d3f89d879c597074834fc7d).

## Method and scope

This was a targeted, read-only inventory and source review of the baseline,
covering root conventions and representative Omics, Proteomics, formulation,
hit-identification, and synthetic-chemistry implementations. No existing domain
workflow or scientific benchmark was executed for this audit. Findings based on
source inspection are identified as such; historical scientific results were not
revalidated. The companion core tests validate only newly added infrastructure.

## Observed baseline

| Item | Observation |
|---|---|
| Tracked files | 18,887, including scientific outputs and reference assets |
| Environment directories | 13 |
| Root installable runtime | None at the audited revision |
| Python project manifests | One `pyproject.toml`, under `formulation_environment` |
| GitHub Actions workflows | None; `.github` contained the PR template |
| Proteomics tasks | Seven task definitions with evaluators |
| Omics tasks | Eight task definitions |
| Shared training adapter and promotion controller | Not present in the reviewed baseline |

Counts were obtained from the tracked Git tree, not the partial checkout. They
describe repository organization; they do not establish scientific coverage or
the number of training-ready tasks.

The root [README](../../README.md) and [contribution guide](../../CONTRIBUTING.md)
already distinguish task definitions, configurations, runs, results, and benchmark
definitions. They explicitly separate technical checks from scientific and
experimental validation. These conventions provide a useful foundation to encode
in executable contracts.

## Findings requiring action before training

### 1. Omics scorer contains an import blocker

At the audited revision,
[`graders/common.py`](../../environments/Omics_analysis/scripts/pbmc3k_benchmark/graders/common.py)
contains clustering-grader code. It imports `ari_nmi`, `clip01`, `homogeneity`, and
`majority_macro_recall` from itself, but does not define those helpers. Static
inspection finds only a top-level `grade` function. The
[parent scorer](../../environments/Omics_analysis/scripts/pbmc3k_benchmark/score.py)
also imports `CANARY` and `Ctx` from that module, where they are absent.

The clustering module also contains annotation-related imports. Restore module
integrity and qualify the whole grader suite before wrapping it. This conclusion
comes from source inspection, not a successful or failed execution of the suite.
The additive core does not repair these domain files.

### 2. Omics aggregation permits omission-based score inflation

The [scorer](../../environments/Omics_analysis/scripts/pbmc3k_benchmark/score.py)
drops components with a `None` score and divides by the sum of the remaining
weights. It records coverage separately, which is useful for descriptive reports.
Using the aggregate alone as a training reward could favor withholding a difficult
optional artifact.

Before training, declare required artifacts, preserve the fixed rubric denominator,
and distinguish an omitted submission from a failed evaluator. The new shared
aggregator implements those arithmetic semantics; each domain still needs a
reviewed mapping to them.

### 3. Reference visibility needs an execution boundary

The [Omics README](../../environments/Omics_analysis/README.md) and
[Proteomics scoring guide](../../environments/Proteomics_analysis/benchmark/SCORING.md)
describe evaluator-only reference assets. Such assets and saved solutions are
present in a public repository, and the current instructions ask agents not to
consult them. These are useful public development tasks, but that instruction
does not provide process isolation or establish unseen evaluation data.

Preserve the public records and label their exposure. Package only allowed inputs
for agent execution; run the evaluator with separate access to reference assets.
New withheld tasks require genuinely new, appropriately separated source material.
Moving public answers to a different directory does not make them unseen.

### 4. Proteomics is a promising first migration, with qualification work

The [scoring guide](../../environments/Proteomics_analysis/benchmark/SCORING.md)
documents schema checks, raw metrics, synthetic truth, reference methods, and
task-specific weights. Those features make the analytical tasks a practical
starting point for a shared interface.

Before training, test whether selective omission or modification of observed
values can earn inappropriate credit. For example, Task 01 treats integrity as a
weighted component and assesses imputation on retained rows. Domain reviewers
must decide which requirements are hard constraints and verify the behavior with
adversarial cases. Keep the scientific objective distinct from the convenience of
a scalar score.

The [environment specification](../../environments/Proteomics_analysis/ENVIRONMENT_SPEC.md)
explicitly states that the environment is not packaged as an installable
application and has no dependency lockfile or single pinned, tested runtime.
The scoring guide requires separate processes for Tasks 05–07 because different
helpers share the `reference_pipelines` import name. Isolate existing graders
during migration and pin their runtime before claiming reproducibility.

### 5. Historical scientific scores are not automatic ground truth

The [hit-identification specification](../../environments/small-molecule-hit-identification/ENVIRONMENT_SPEC.md)
requires manual review of scientific interpretation. Its provenance checks are
valuable, but technical consistency is not an independent correctness reward.

The [synthetic-chemistry status](../../environments/synthetic_chemistry/STATUS.md)
identifies a research prototype and missing historical model/runtime details.
Extract independently checkable analytical subproblems first. Keep historical
predictions and manual scientific assessments under their original evidence labels.

## Recommended migration order

| Priority | Work | Acceptance evidence |
|---|---|---|
| 1 | Shared identity/reward contracts and public analytical fixture | Adversarial contract tests and a reproducible local example |
| 2 | Selected Proteomics analytical tasks | Pinned evaluator, independent reference checks, valid alternatives and invalid submissions |
| 3 | Repair Omics module structure and reward aggregation | Import/integration checks, rubric review, omission and equivalence tests |
| 4 | Formulation constraints and general numerical/data-analysis tasks | Explicit units and constraints, deterministic replay, bounded scientific claims |
| 5 | Broader chemistry and multi-step agent workflows | Independent verifiers, source-grouped evaluation, measured cost and transfer |

The companion v0.1 change addresses the first row only. It adds no experimental
evidence, modifies no existing domain result, and reports no model training gain.
The [roadmap](roadmap.md) describes the subsequent training and recursive
improvement work, with explicit outcome gates.
