## Summary and rationale

Reorganizes CRISPR-Design to follow the repository structure in README.md and CONTRIBUTING.md, standardizes run naming, and organizes benchmark documentation by scientific task. Benchmark definitions, execution results and execution scripts now have distinct locations, with updated navigation and validation.

Changes in the two update commits:

1. **Repository structure and evidence organization** (`85b7f51`): moves the seven completed benchmark execution packages from `benchmark/` to `results/benchmarks/`, moves their original inference scripts to `scripts/benchmarks/`, updates provenance destination paths, repairs stale `runtime/` references to `src/`, and updates the environment documentation and validators. Normalizes `Run1_20261110` to `Run-1_2026-11-10`, preserving the existing Run-2 and Run-4 campaign identifiers. Updates `.gitignore` so lightweight task reports, provenance and actual input briefs can be tracked while raw task outputs and reference assets remain local.
2. **Task-based benchmark navigation** (`78a2bf1`): replaces model-named benchmark definition directories with task-named directories. Each task index links the applicable completed evaluations, reports and limitations. Shared evaluations reference the same execution records rather than being counted as independent task replications.
3. **Historical-evidence restoration and run traceability** (pending commit): restores the `execution_history/` archive byte-for-byte from the commit before it was dropped (`e4868dd`; 283 tree entries, all identical), and adds the run lineage — `benchmark/run_registry.json` (4 runs, 27 executions, each linked to its task, configuration, run metadata and results), a run-history and comparison section on all 13 task benchmark pages with published references, `benchmark/run_comparison.csv` generated from the recorded evidence (262 measurements, each naming its source file), and `tests/test_run_traceability.py` (13 checks) plus `scripts/benchmarks/build_run_comparison.py --check` to keep tables and registry from drifting.

Rationale: reviewers and agents should find evidence by task, distinguish definitions from recorded outputs, and follow paths that resolve. Scientific artifacts retain their original hashes; moving or renaming files does not create new experimental evidence.

## Related issue and ownership

Related issue: **#192**, supplied in the requested PR format; confirm that it covers this CRISPR-Design maintenance work before linking it as a closing issue.

Owner: **esther373**, as supplied in the requested format (branch `imran/crispr-design`).

Requested reviewer or responsible team: **TBD** — a science-environments maintainer, with a reviewer familiar with CRISPR benchmark evidence where appropriate. Reviewers have not been requested through this change.

## Contribution type and deliverables

**Type:** repository maintenance + documentation + configuration, with supporting validation updates.

**Environment status:** unchanged — partial runtime with executed computational model benchmarks. Protocol remains v0.1 and thresholds remain DRAFT. This update does not install models, rerun inference, calibrate gates or establish additional scientific validity.

Current tracked CRISPR-Design content comprises **187 files**; counts below describe the resulting package, not newly created files.

| Area | Content |
| --- | --- |
| `environments/CRISPR-Design/` root (5) | README, ENVIRONMENT_SPEC, STATUS, MODELS_AND_TOOLS and `.gitignore`; structure, paths and evidence availability updated |
| `benchmark/` (12) | Eight task-named benchmark indexes and evaluation definitions; README, BENCHMARK_RUNS and JSON/CSV completed-only registry |
| `results/` (122) | Task records, first-run input snapshots and stage-1 record, seven completed benchmark execution packages, provenance manifests, result indexes and HISTORY.md |
| `scripts/` (7) | Six original benchmark inference recipes and execution-script documentation |
| `src/` (4) | Runtime contracts, backend probe and two knockout workflow implementations; references repaired and probe environment path derived from its file location |
| `tests/` (6) | Package, benchmark and first-run validators, acceptance plan and recorded validation results |
| `tasks/` (14) | Existing 13 task documents plus index; links updated to the new evidence locations |
| `config/` (17) | Existing environment policy, two schemas, draft thresholds and 13 illustrative example briefs; scientific settings unchanged |

Benchmark directories now match task filenames:

```text
benchmark/
├── 001_crispr_design_general/
├── 002_crispr_knockout/
├── 003_crispr_therapeutic-in-vivo/
├── 004_crispr_variant-correction/
├── 005_crispr_base-editing/
├── 006_crispr_prime-editing/
├── 009_crispr_rna-targeting-cas13/
└── 011_crispr_library-screen-design/
```

Only tasks supported by completed evaluations have benchmark directories. Model identifiers remain in the execution registry, result packages and script paths to preserve artifact identity. The eight task indexes reference seven evaluations, not eight independent benchmark runs.

## Validation and evidence

Checks performed locally during the 2026-11-27 updates:

1. **Package validation — `tests/validate_spec.py`: 10/10 PASS.** Checks cover core files, task structure, schemas, example briefs, YAML invariants, threshold provenance, relative links in 26 core documents, completed registry paths and task definitions, run naming and the backend probe. Recorded: [validation.json](environments/CRISPR-Design/tests/validation.json).
2. **Artifact preservation — 48/48 destination hashes match.** `sha256sum -c PROVENANCE.sha256` passed from `results/benchmarks/`. Of 69 relocated tracked files, 67 remained byte-identical; only the two provenance manifests changed to record new destination paths. Source handles and scientific artifact hashes were retained. Manifest: [PROVENANCE.json](environments/CRISPR-Design/results/benchmarks/PROVENANCE.json).
3. **Publication integrity — `tests/test_completed_benchmarks.py`: 6/6 PASS** (was 4/6 before the archive restoration). All 48 destination hashes and all 48 source hashes match; the three source handles that point into the historical archive resolve again. Recorded: [completed_benchmarks_validation.json](environments/CRISPR-Design/tests/completed_benchmarks_validation.json).
4. **Run traceability — `tests/test_run_traceability.py`: 13/13 PASS.** Registry links resolve (175 file links, 21 definition anchors); no unregistered run directory; the seven active executions agree with the completed-only ledger; all 13 task pages carry a four-run table; the 269-file archive inventory and the 399 Run-2 campaign artifacts match their SHA-256; all 18 Run-4 correlations equal the Run-3 rows exactly; comparison tables rebuild without drift; 641 document links resolve. Recorded: [run_traceability_validation.json](environments/CRISPR-Design/tests/run_traceability_validation.json). Mutation-tested: a nudged CSV value and a dangling registry link are both caught and named.
4. **Final structure and documentation checks:** all eight benchmark directory names match supported task filenames; 356 relative links resolve, including evaluation anchors in task benchmark indexes. JSON/CSV registry report paths and run IDs agree with execution records. All 91 Git-visible JSON files checked during restructuring parsed successfully. `git diff --check` passed.
5. **Git exclusions:** lightweight task evidence is visible to Git; raw task `artifacts/` and reference assets remain excluded. The reorganization checks found no exposed raw task artifacts or reference assets.

**Checks not run and why:** first-run scientific execution and `tests/test_first_run.py` were not rerun for this structural update; the retained evidence lacks stage-2 outputs. No fresh model inference, clean-environment backend installation, CI execution or wet-lab validation was performed. The native-inference integrity check reads existing verification records; it does not execute the models again.

## Limitations and open questions

- **Historical evidence (resolved):** the `execution_history/` archive was dropped from the repository in commit `ff7234f` (whose message describes work on a different environment) and has been restored byte-for-byte from the preceding commit; all 269 inventoried files match their SHA-256 and both previously failing integrity checks now pass. The restoration, its verification and the stale `runtime` symlink are documented in [HISTORY.md](environments/CRISPR-Design/results/HISTORY.md).
- **First-run retention gap:** Run-1 stage-2 outputs remain absent. Full run validation requires those outputs and the external scientific runtimes/reference assets. See [runtime contracts](environments/CRISPR-Design/src/CONTRACTS.md).
- **Limited portability:** large task artifacts, reference genomes, model weights and runtime environments are local or external. A fresh clone does not contain all assets required for execution.
- **Scientific boundaries:** completed benchmarks validate model endpoints, not complete applications or therapeutic safety. No wet-lab validation is claimed; draft gates and existing task restrictions remain unchanged.
- **Broader branch scope:** the current branch comparison against local `main` also includes Gene-Silencing-RNA-Design and research changes inherited from earlier work. This description covers the CRISPR-Design reorganization commits above. Review the full branch diff before submission; isolate these commits if a focused maintenance PR is required.
- **Ownership and issue linkage:** confirm #192, ownership and reviewer assignment before submission. This file prepares the PR description; it does not create or submit a GitHub PR.

## Checklist

- [ ] The PR is focused and linked to its tracking issue. *(Confirm #192 and review inherited branch scope.)*
- [x] Applicable structural acceptance criteria have been checked. *(Package 10/10; traceability 13/13; benchmark integrity 6/6; artifact hashes 48/48 destinations and 48/48 sources; archive inventory 269/269.)*
- [x] Existing scientific claims and illustrative values retain their evidence boundaries. *(No new efficacy, safety or application-validation claim is introduced.)*
- [x] Environment status and reproducibility details are accurate for this update. *(Status unchanged; missing archive, external assets and stage-2 retention gap documented.)*
- [ ] No credentials, restricted data or unnecessary generated artifacts are included. *(Raw artifact exclusions checked; complete the full PR content review before submission.)*
- [ ] Appropriate reviewers have been requested.

Review outcome: pending; no approval or merge is claimed.
