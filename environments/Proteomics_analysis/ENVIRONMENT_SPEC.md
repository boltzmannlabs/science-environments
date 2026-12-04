# Environment Specification

This repository contains saved proteomics analysis outputs, historical execution records, archived analysis scripts/code cells, and standalone benchmark evaluators. It is not packaged as an installable Python application and does not currently include a dependency lockfile.

## Recommended environment

- **Python:** 3.11 or newer
- **Operating system:** Linux, macOS, or Windows with a standard Python 3 installation
- **Input formats:** CSV and tab-separated text (TSV)
- **Hardware:** No GPU or other specialized hardware is required

The repository does not define a single pinned, tested environment for all tasks.

## Python packages

Install the following packages to run all seven benchmark evaluators and their reference helpers:

```bash
python -m pip install numpy pandas scipy scikit-learn
```

Package roles:

| Package | Used for |
| --- | --- |
| NumPy | Numeric arrays and numerical calculations |
| pandas | Reading and processing protein and peptide tables |
| SciPy | Statistical tests, distributions, and optimization |
| scikit-learn | Imputation helpers and evaluation metrics |

No plotting library is required for evaluation. The evaluators implement multiple-testing correction directly and do not require statsmodels.

## Dependencies by task

| Task | Evaluator and reference-helper dependencies |
| --- | --- |
| TASK-001-proteomics-synthetic-imputation | NumPy, pandas, scikit-learn |
| TASK-002-proteomics-synthetic-normalization | NumPy, pandas, SciPy, scikit-learn |
| TASK-003-proteomics-synthetic-differential-expression | NumPy, pandas, SciPy, scikit-learn |
| TASK-004-proteomics-synthetic-protein-quantification | NumPy, pandas |
| TASK-005-proteomics-end-to-end-mixed-proteome | NumPy, pandas, SciPy |
| TASK-006-proteomics-end-to-end-real-world-qc | NumPy, pandas, SciPy |
| TASK-007-proteomics-end-to-end-spike-in-low-abundance | NumPy, pandas, SciPy |

Evaluation reads completed outputs from `results/<task-folder>/<run-id>/artifacts/` (see the [run identifier mapping](README.md#run-identifiers)); it does not require the agent's original analysis code or execution environment.

## Reproducibility

For reproducible evaluation, record the Python and package versions used and retain an environment export or lockfile alongside new evaluation reports. Installing unpinned packages does not guarantee identical results across environments. Software versions mentioned in an agent's analysis report describe that analysis run, not necessarily the environment used for benchmark evaluation.

## Running evaluators

From the repository root, inspect evaluator options with:

```bash
python3 -B benchmark/evaluation/<task-folder>/evaluation.py --help
```

Tasks 01–04 and 06 require a truth directory; Tasks 05 and 07 derive truth from the input annotations and experiment design. See [benchmark/SCORING.md](benchmark/SCORING.md#running-an-evaluation) for input paths, run selection, and evaluation commands, and [README.md](README.md) for the repository layout.

## Historical execution archive

See [runs/README.md](runs/README.md) for the 14 execution records and [scripts/README.md](scripts/README.md) for archived code. JSON record paths are environment-relative. Existing task input files are referenced by checksum; saved output manifests and benchmark reports retain their contents.

Public script copies replace private path/setup references with repository-relative defaults and optional environment overrides. Some recovered cells still share interpreter state or depend on intermediate files and the `sci_tools` runtime. The recommended evaluator environment above is not a verified analysis environment for every script. New execution outputs default to a separate `work/` workspace, not the historical result directories.

Run records link historical settings in the original manifests and reports. Original code revisions and resolved runtime snapshots are not fully available. Execution-event logs are reconstructed message indexes, not original terminal-output logs.

## Task, run, and result contracts

Task definitions live at `tasks/<task-folder>/task.md`. Their preserved input datasets are referenced, without duplication, by SHA256 from run input manifests. Each dated execution has exactly one full descriptive task ID, matching the task-folder name, and one unique run ID.

`runs/<task-folder>/<run-id>/run.json` links its task, input/script manifests, timing/model evidence, result package and saved benchmark report. JSON-managed paths are relative to this environment root; public evidence references do not expose private execution locations. Original code revisions and exact resolved runtime settings are unknown rather than inferred.

`results/<task-folder>/<run-id>/REPORT.md` summarizes the archived execution; `provenance.json` links the run and records the actual preserved artifacts and checksums. Saved analysis outputs are under `artifacts/`, and historical evaluator JSON reports are under `evaluation/`. Input/reference datasets remain distinct from generated outputs.

`benchmark/definitions/<task-folder>/` documents evaluation objectives and scoring. Ground truth and associated reference metadata live under `benchmark/reference_data/<task-folder>/`. Evaluators and their same-directory helper modules live under `benchmark/evaluation/<task-folder>/`. An evaluation points `--results` at the selected `artifacts/` folder, not the package root; the truth directory, where required, is `benchmark/reference_data/<task-folder>/`.

## Acceptance, status and evidence limits

Technical archival acceptance covers valid metadata, consistent identifiers, resolvable links, syntax and matching checksums. It does not establish scientific correctness, methodological suitability or performance on additional data. Saved evaluation gates/scores are historical claims retained without recomputation; see [STATUS.md](STATUS.md).

Recovered runs are historical imports. Their completion statuses reflect original completion messages and surviving matching outputs rather than a new scientific execution. Recovered code cells may include exploratory or failed verification steps, labelled in their manifests. These are preserved evidence, not additional successful analyses.

This environment provides an archive and standalone evaluators. Analysis settings remain in the historical manifests, reports and scripts, and original artifact basenames are preserved. See [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) for model/tool provenance and version limitations.

## Public execution paths

Run scripts from the environment root. `PROTEOMICS_INPUT` can override the preserved task input; its default is the matching dataset under `tasks/<task-folder>/`. `PROTEOMICS_OUTPUT` can override the new artifact destination; the default is `work/<task-folder>/<run-id>/artifacts/`. `PROTEOMICS_WORKDIR` controls scratch/cache location for code that needs intermediate files and defaults to `work/<task-folder>/<run-id>/`. These options select paths and do not install missing dependencies or restore persistent interpreter state.

Public reports and metadata omit private account/workspace/session identifiers. Public script copies contain path/setup adjustments, and selected saved report text uses repository-relative input references. Original and published hashes are recorded separately in manifests/provenance. Private originals are retained outside the published tree; their locations are not public metadata. These adjustments do not represent recomputed analyses or benchmark scores.
