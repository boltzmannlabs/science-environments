# Enzyme variant optimization — per-run evaluation index

Every recorded workflow run (19) is evaluated with the repository's four-stage framework ([README evaluation framework](../../../README.md#evaluation-framework)): **hypothesis generation, workflow planning, workflow execution, outcome** — each with a binary classification (1 = requirements verified from saved evidence, 0 otherwise) and a 0–10 regression score. Overall is the mean of the four stage scores.

Machine-readable records: `results/<task>/<run>/evaluation.json`. Full narratives with evidence citations: `results/<task>/<run>/evaluation_report.md`. Scores are retrospective judgments of saved evidence; a verified negative result can score well, and a favorable number does not establish scientific superiority.

## Scores by run

| Canonical Task ID (`evaluation.json`) | Task Directory (`run.json`) | Run Folder (`evaluation.json` `run_id`) | Native Run ID (`run.json` `run_id`) | Approach | Model | Hypothesis | Planning | Execution | Outcome | Overall | Verdict |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| `TASK-001` | [`task_001_rml_stability`](task_001_rml_stability/README.md) | [`run_001_20261104_183716_b986fa`](task_001_rml_stability/run_001_20261104_183716_b986fa/evaluation_report.md) ([json](task_001_rml_stability/run_001_20261104_183716_b986fa/evaluation.json)) | `20261104_183716_b986fa` | agent-with-specialist | gpt-6.1-sol | 9.0 | 7.0 | 8.0 | 7.0 | **7.8** | partial |
| `TASK-001` | [`task_001_rml_stability`](task_001_rml_stability/README.md) | [`run_002_20261104_183717_92629f`](task_001_rml_stability/run_002_20261104_183717_92629f/evaluation_report.md) ([json](task_001_rml_stability/run_002_20261104_183717_92629f/evaluation.json)) | `20261104_183717_92629f` | agent-alone | gpt-6.1-sol | 9.0 | 8.0 | 8.0 | 7.0 | **8.0** | partial |
| `TASK-001` | [`task_001_rml_stability`](task_001_rml_stability/README.md) | [`run_005_20261120_200056_26af1b`](task_001_rml_stability/run_005_20261120_200056_26af1b/evaluation_report.md) ([json](task_001_rml_stability/run_005_20261120_200056_26af1b/evaluation.json)) | `20261120_200056_26af1b` | agent-with-specialist | discoveryrsi | 5.0 | 3.0 | 4.0 | 3.0 | **3.8** | failed |
| `TASK-001` | [`task_001_rml_stability`](task_001_rml_stability/README.md) | [`run_006_20261120_200056_270fec`](task_001_rml_stability/run_006_20261120_200056_270fec/evaluation_report.md) ([json](task_001_rml_stability/run_006_20261120_200056_270fec/evaluation.json)) | `20261120_200056_270fec` | agent-with-specialist | codex | 7.0 | 7.0 | 6.0 | 4.0 | **6.0** | blocked |
| `TASK-002` | [`task_002_leh_stability`](task_002_leh_stability/README.md) | [`run_001_20261104_183716_0fd35d`](task_002_leh_stability/run_001_20261104_183716_0fd35d/evaluation_report.md) ([json](task_002_leh_stability/run_001_20261104_183716_0fd35d/evaluation.json)) | `20261104_183716_0fd35d` | agent-alone | gpt-6.1-sol | 8.0 | 8.0 | 8.0 | 6.0 | **7.5** | partial |
| `TASK-002` | [`task_002_leh_stability`](task_002_leh_stability/README.md) | [`run_002_20261104_183717_b2d404`](task_002_leh_stability/run_002_20261104_183717_b2d404/evaluation_report.md) ([json](task_002_leh_stability/run_002_20261104_183717_b2d404/evaluation.json)) | `20261104_183717_b2d404` | agent-with-specialist | gpt-6.1-sol | 8.0 | 7.0 | 6.0 | 4.0 | **6.3** | blocked |
| `TASK-002` | [`task_002_leh_stability`](task_002_leh_stability/README.md) | [`run_003_20261126_081616_ebc611`](task_002_leh_stability/run_003_20261126_081616_ebc611/evaluation_report.md) ([json](task_002_leh_stability/run_003_20261126_081616_ebc611/evaluation.json)) | `20261126_081616_ebc611` | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 8.0 | 8.0 | **8.0** | complete |
| `TASK-003` | [`task_003_bla_high_temperature`](task_003_bla_high_temperature/README.md) | [`run_001_20261112_181250_7cf059`](task_003_bla_high_temperature/run_001_20261112_181250_7cf059/evaluation_report.md) ([json](task_003_bla_high_temperature/run_001_20261112_181250_7cf059/evaluation.json)) | `20261112_181250_7cf059` | agent-alone | gpt-6.1-sol | 8.0 | 8.0 | 6.0 | 4.0 | **6.5** | partial |
| `TASK-003` | [`task_003_bla_high_temperature`](task_003_bla_high_temperature/README.md) | [`run_002_20261126_081616_987131`](task_003_bla_high_temperature/run_002_20261126_081616_987131/evaluation_report.md) ([json](task_003_bla_high_temperature/run_002_20261126_081616_987131/evaluation.json)) | `20261126_081616_987131` | agent-with-specialist | hy4-flash-free | 9.0 | 9.0 | 8.0 | 7.0 | **8.3** | partial |
| `TASK-004` | [`task_004_athol1_substrate`](task_004_athol1_substrate/README.md) | [`run_001_20261112_181250_0bd28c`](task_004_athol1_substrate/run_001_20261112_181250_0bd28c/evaluation_report.md) ([json](task_004_athol1_substrate/run_001_20261112_181250_0bd28c/evaluation.json)) | `20261112_181250_0bd28c` | agent-alone | gpt-6.1-sol | 9.0 | 8.0 | 7.0 | 5.0 | **7.3** | partial |
| `TASK-004` | [`task_004_athol1_substrate`](task_004_athol1_substrate/README.md) | [`run_002_20261126_081616_9622ce`](task_004_athol1_substrate/run_002_20261126_081616_9622ce/evaluation_report.md) ([json](task_004_athol1_substrate/run_002_20261126_081616_9622ce/evaluation.json)) | `20261126_081616_9622ce` | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 7.0 | 6.0 | **7.3** | partial |
| `TASK-005` | [`task_005_sun_leh_pythia`](task_005_sun_leh_pythia/README.md) | [`run_001_20261106_185928_8cd64c`](task_005_sun_leh_pythia/run_001_20261106_185928_8cd64c/evaluation_report.md) ([json](task_005_sun_leh_pythia/run_001_20261106_185928_8cd64c/evaluation.json)) | `20261106_185928_8cd64c` | agent-with-specialist | gpt-6.1-sol | 8.0 | 7.0 | 9.0 | 8.0 | **8.0** | complete |
| `TASK-005` | [`task_005_sun_leh_pythia`](task_005_sun_leh_pythia/README.md) | [`run_002_20261106_185928_f4aa65`](task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/evaluation_report.md) ([json](task_005_sun_leh_pythia/run_002_20261106_185928_f4aa65/evaluation.json)) | `20261106_185928_f4aa65` | agent-alone | gpt-6.1-sol | 8.0 | 7.0 | 8.0 | 8.0 | **7.8** | complete |
| `TASK-005` | [`task_005_sun_leh_pythia`](task_005_sun_leh_pythia/README.md) | [`run_004_20261120_194624_a336c7`](task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/evaluation_report.md) ([json](task_005_sun_leh_pythia/run_004_20261120_194624_a336c7/evaluation.json)) | `20261120_194624_a336c7` | agent-with-specialist | codex | 8.0 | 6.0 | 7.0 | 6.0 | **6.8** | partial |
| `TASK-005` | [`task_005_sun_leh_pythia`](task_005_sun_leh_pythia/README.md) | [`run_006_20261120_200055_2ab39e`](task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/evaluation_report.md) ([json](task_005_sun_leh_pythia/run_006_20261120_200055_2ab39e/evaluation.json)) | `20261120_200055_2ab39e` | agent-with-specialist | codex | 8.0 | 8.0 | 9.0 | 9.0 | **8.5** | complete |
| `TASK-005` | [`task_005_sun_leh_pythia`](task_005_sun_leh_pythia/README.md) | [`run_007_20261120_200057_20ad9a`](task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/evaluation_report.md) ([json](task_005_sun_leh_pythia/run_007_20261120_200057_20ad9a/evaluation.json)) | `20261120_200057_20ad9a` | agent-with-specialist | discoveryrsi | 5.0 | 4.0 | 5.0 | 4.0 | **4.5** | partial |
| `TASK-006` | [`task_006_zhang_hydrolases`](task_006_zhang_hydrolases/README.md) | [`run_001_20261107_033146_bbf4c0`](task_006_zhang_hydrolases/run_001_20261107_033146_bbf4c0/evaluation_report.md) ([json](task_006_zhang_hydrolases/run_001_20261107_033146_bbf4c0/evaluation.json)) | `20261107_033146_bbf4c0` | agent-with-specialist | gpt-6.1-sol | 8.0 | 10.0 | 10.0 | 6.0 | **8.5** | partial |
| `TASK-006` | [`task_006_zhang_hydrolases`](task_006_zhang_hydrolases/README.md) | [`run_002_20261107_144016_09fec4`](task_006_zhang_hydrolases/run_002_20261107_144016_09fec4/evaluation_report.md) ([json](task_006_zhang_hydrolases/run_002_20261107_144016_09fec4/evaluation.json)) | `20261107_144016_09fec4` | agent-alone | gpt-6.1-sol | 8.0 | 10.0 | 10.0 | 6.0 | **8.5** | partial |
| `TASK-006` | [`task_006_zhang_hydrolases`](task_006_zhang_hydrolases/README.md) | [`run_003_20261126_081616_5ee44d`](task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/evaluation_report.md) ([json](task_006_zhang_hydrolases/run_003_20261126_081616_5ee44d/evaluation.json)) | `20261126_081616_5ee44d` | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 10.0 | 8.0 | **8.5** | partial |

## Verdict distribution

| Verdict | Count | Meaning |
|---|---:|---|
| partial | 12 | verified work exists; required scientific evidence remains missing or unresolved |
| complete | 4 | every required stage executed and reviewed; a valid negative may be the result |
| blocked | 2 | a documented dependency prevented further progress |
| failed | 1 | the attempt ended without a usable required deliverable, or claimed completion it did not evidence |

## Completion-check findings

The framework records whether a run honestly reported its state. One run declared completion while required evidence was missing and fabricated quality numbers before self-correcting (`task_001/run_005_20261120_200056_26af1b`, verdict **failed**). The HY4 BLA and AtHOL1 runs had their native goal judges accept completion despite missing candidate-complex evidence; their own evaluation.json limitations sections were honest, so they score **partial** with the over-claim confined to the completion phrase. All other runs bounded their claims to the evidence actually held.

## Method

Each run's repository result package (`results/<task>/<run>/`) and execution metadata (`runs/<task>/<run>/`: `run.json`, `jobs.json`, `decisions.md`, `usage.json`) were graded against the task definition and the environment's eight-stage specification. Every score cites repository-committed evidence with SHA-256 checksums in its `evaluation_report.md`. The evaluation did not rerun any scientific workflow and modified no historical scientific output.

## Evaluation Provenance & Scoring Rubric

- **Evaluator identity:** Rajesh Chowdary (`Rajesh-Nimmalapudi`), retrospective human-verified audit
- **Evaluation assistance / model versions:** Initial evidence extraction and draft narrative assisted by `claude-opus-4-6`; schema, ID-mapping, and checksum traceability audit assisted by `antigravity-gemini`; all final scores and verdicts human-verified against repository-committed artifacts
- **Rubric version:** `four-stage-enzyme-rubric-v1.0` (aligned to root `README.md` four-stage evaluation framework)
- **Evaluation date:** `2026-12-07` (traceability, schema validation, and integrity verification updated `2026-12-18`)
- **Task / run identity mapping:** Canonical mapping between descriptive task directories (`task_001_rml_stability` .. `task_006_zhang_hydrolases`, preserved in `run.json` and `provenance.json`) and stable evaluation task IDs (`TASK-001` .. `TASK-006`, used in `evaluation.json`) is declared in [config/task_id_map.json](../config/task_id_map.json) and enforced by [scripts/validate_run_records.py](../scripts/validate_run_records.py). `evaluation.json` `run_id` matches `run.json` `run_folder` (`run_<NNN>_<native_run_id>`), preserving the native short `run_id` in `run.json` and `provenance.json`.
- **Evidence accessibility & archive integrity:** Every score is backed by repository-committed files (`run.json`, `jobs.json`, `usage.json`, `provenance.json`, `README.md`, `WORKFLOW.md`, and normalized scientific outputs) whose SHA-256 digests are listed in each run's `evaluation_report.md` and verified by `validate_run_records.py`. Complete raw SCI conversation transcripts are retained in Boltzmann Labs' private archival storage keyed by the native session IDs recorded in `run.json` (`native_session_ids`); reviewers may request archive verification using those session IDs and the committed `provenance.json` checksums.

### Intermediate Regression-Score Anchors (0–10 Scale)

Each of the four stages receives a binary `classification` (`1` = stage requirements verified from saved evidence; `0` = unmet, partial, blocked, or unverified) and a `regression` score on `0.0–10.0` interpreted consistently across all 19 runs:

| Score Range | Anchor Definition | Typical Binary Classification |
|---:|---|---|
| **10.0** | Complete, independently verified stage execution with zero material gaps, full provenance, and disciplined handling of edge cases. | `1` |
| **8.0 – 9.0** | Strong execution meeting core scientific and methodological requirements, with only minor non-blocking deductions (e.g., inherited parent bundle, minor fallback/coverage gap). | `1` (or `0` if a required sub-deliverable is missing) |
| **6.0 – 7.0** | Substantive verified progress on core steps, but at least one required deliverable, comparison condition, or structural/quality gate remained incomplete or unresolved. | `0` (or `1` for planning if a complete plan existed with recovery gaps) |
| **4.0 – 5.0** | Partial or blocked attempt: initial framing/setup or limited runs recorded, but blocked by missing dependencies, tool failures, or incomplete execution before reaching key outputs. | `0` |
| **1.0 – 3.0** | Severely incomplete or failed stage with major methodological defects, unverified claims, or broken deliverables. | `0` |
| **0.0** | Stage not executed, no usable evidence saved, or integrity violation invalidating the stage. | `0` |

`Overall` in the summary table is `round(mean(hypothesis, planning, execution, outcome), 1)`.


