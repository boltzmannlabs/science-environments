# Models and tools

## Agents

Across the recorded executions, Run 1 used GPT-6-sol and every Run 2 used DiscoveryRSI. Tasks 01–03 and 09–10 currently have only a Run 1 record; Tasks 04–08 have Run 1 and Run 2 records. Exact model checkpoint/build, provider and licensing terms are not recorded.

## Analysis software

Reported software versions and methods are recorded in run metadata and result summaries where available. These are historical claims and were not all independently verified; no package availability, installation or license audit was performed.

| Tool family | Recorded role | Version/source evidence |
|---|---|---|
| Python, NumPy, pandas, SciPy | Data handling and statistics | Per-run manifest or summary |
| Scanpy, AnnData, h5py | Single-cell/spatial objects, preprocessing and analysis | Tasks 01–08 source scripts and reported versions |
| Scrublet | Doublet assessment | Tasks 01 and 04 manifests |
| igraph, leidenalg, UMAP, scikit-learn | Clustering, embeddings, graph and factor analysis | Per-run manifests/summaries |
| PyDESeq2 | Donor-paired stimulation differential expression | Task 05 summaries/scripts |
| statsmodels | Statistical utilities | Reported environments; role varies by script |
| matplotlib, seaborn | Plots | Per-run summaries/scripts |
| requests | Source downloads | Recovered downloader/analysis code |
| openpyxl | Spreadsheet reference evaluation | Historical scorer metadata |

Task 09 and 10 scripts implement paired empirical-Bayes analyses; their reports explain departures from count-based approaches. Treat methodological suitability as a scientific review question, not as established by structural checks. Statistical `model` fields describe analysis methods, not the identity of the AI agent.

## Dependencies and execution

Recorded dependency combinations are historical and may need verification before installation. Recovered analysis scripts are not executed by archive checks.

Structural and provenance checks are separate from scientific script execution. Recovered scientific scripts require their corresponding packages and original input layout; they were not executed as part of the archive checks.

## Validation dependencies

| Check | Needs | What it does |
|---|---|---|
| [validate_structure.py](scripts/validate_structure.py) | Python standard library, plus git to compare pre-migration checksums with the base commit | Reads records, resolves paths and compares checksums; never runs recovered code |
| Validator contract tests (`tests/test_validate_structure.py`) | Python standard library | Build small synthetic archives and check one validator rule each |
| Scorer contract tests (`tests/test_pbmc_scorer.py`) | numpy and pandas; skipped when either is missing | Run the repaired PBMC scorer on tiny synthetic fixtures; no archived output is rescored |

The tests run under pytest or the standard-library `unittest` runner; see [Validate this archive](README.md#validate-this-archive). None of them installs a scientific environment, reruns an analysis or evaluates scientific validity.

Scientific packages and models retain their original third-party licenses/access requirements. Tool source URLs and exact license terms are not fully inventoried here; verify them against the actual distributions before redistribution or new execution. See upstream package metadata and [status](STATUS.md) for limitations.
