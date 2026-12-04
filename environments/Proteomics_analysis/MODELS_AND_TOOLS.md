# Models and Tools

This inventory distinguishes original recorded usage from currently verified runtime requirements. Model/task associations come from preserved execution evidence linked in the [run catalogue](runs/README.md). The inventory describes the archived executions and evaluator requirements.

## Models

| Executions | Recorded model | Role | Version/checkpoint and validation limits |
| --- | --- | --- | --- |
| First execution of TASK-001-proteomics-synthetic-imputation–TASK-007-proteomics-end-to-end-spike-in-low-abundance | `gpt-6-sol` | Analysis agent | Exact provider build/checkpoint not independently verified. |
| Second execution of TASK-001-proteomics-synthetic-imputation–TASK-007-proteomics-end-to-end-spike-in-low-abundance | `discoveryrsi` | Analysis agent | Model family label. |

Recorded model-usage intervals overlap the task execution window. Title-generation, approval and background-review calls are excluded from the task-model association. Model licensing terms, weights provenance and access requirements were not independently inventoried; consult the original provider/deployment records before reuse. Recorded model identifiers do not independently verify provider builds or checkpoints.

## Evaluator software

| Tool | Role | Version and source |
| --- | --- | --- |
| Python | Evaluator execution and archival metadata handling | Evaluator guidance recommends 3.11+; no single pinned/tested analysis runtime. |
| NumPy | Numeric arrays and numerical calculations | Unpinned evaluator dependency; [package metadata](https://pypi.org/project/numpy/). |
| pandas | Protein/peptide table IO and bookkeeping | Unpinned evaluator dependency; [package metadata](https://pypi.org/project/pandas/). |
| SciPy | Statistical distributions, tests and optimization | Unpinned evaluator dependency; [package metadata](https://pypi.org/project/scipy/). |
| scikit-learn | Imputation helpers and evaluation metrics | Unpinned evaluator dependency; [package metadata](https://pypi.org/project/scikit-learn/). |
| Task-specific evaluator/helpers | Validation gates, reference comparisons and weighted scores | Preserved source under [benchmark/evaluation/](benchmark/evaluation/); the source defines exact calculations. |

See [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) for the evaluator dependency matrix. No GPU is required by the documented evaluator workflow. Package availability, exact installed versions and licensing terms were not re-audited; consult each actual distribution's metadata before installation or redistribution.

## Historical analysis software

Archived scripts use Python and, depending on the execution, its standard library, NumPy, pandas, SciPy and statsmodels. Imputation methods and helper APIs vary by run. Versions quoted in saved reports are historical self-reports, not a verified common environment or dependency lockfile. The evaluators do not require statsmodels and implement their own multiple-testing correction.

Some recovered cells require the original `sci_tools` execution runtime and persistent interpreter state. TASK-006-proteomics-end-to-end-real-world-qc's second execution also uses a cached parquet intermediate; the preparation and analysis cells must be considered together. These dependencies are documented in [scripts/README.md](scripts/README.md) and the linked script manifests. Public code copies include repository-relative path/setup adjustments; they are not certified for analysis execution in the evaluator environment. See script manifests for original/published hashes and the script guide for optional path overrides.

Reading archived data and running standalone evaluators does not require model credentials.
