# `enzyme-function-and-retrosynthesis` — Wave-1 Evaluation Index

All **10** packaged Wave-1 runs in `enzyme-function-and-retrosynthesis` evaluated under the repository's four-stage framework ([root README evaluation framework](../../../README.md#evaluation-framework)).

## Scores by run

| Task ID | Run ID | Approach | Model | Goal | Status | Hyp | Plan | Exec | Out | Reward | Verifier OK |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| [`TASK-007`](../tasks/TASK-007-standardized-ec-benchmark-comparison/task.md) | [`run_20261215_053213_1d65e5`](TASK-007/run_20261215_053213_1d65e5/evaluation_report.md) ([json](TASK-007/run_20261215_053213_1d65e5/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `7.0` | `4.0` | `3.0` | `0.0` | `0.00` | `False` |
| [`TASK-008`](../tasks/TASK-008-mcsa-catalytic-residue-localization/task.md) | [`run_20261215_053213_283c4c`](TASK-008/run_20261215_053213_283c4c/evaluation_report.md) ([json](TASK-008/run_20261215_053213_283c4c/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `7.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-008`](../tasks/TASK-008-mcsa-catalytic-residue-localization/task.md) | [`run_20261222_122640_1b2c87`](TASK-008/run_20261222_122640_1b2c87/evaluation_report.md) ([json](TASK-008/run_20261222_122640_1b2c87/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `4.0` | `7.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-011`](../tasks/TASK-011-nonnative-substrate-enzyme-ranking/task.md) | [`run_20261215_053213_efd3bf`](TASK-011/run_20261215_053213_efd3bf/evaluation_report.md) ([json](TASK-011/run_20261215_053213_efd3bf/evaluation.json)) | `agent-alone` | `inkling` | `False` | `blocked` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-011`](../tasks/TASK-011-nonnative-substrate-enzyme-ranking/task.md) | [`run_20261218_075334_8a94f9`](TASK-011/run_20261218_075334_8a94f9/evaluation_report.md) ([json](TASK-011/run_20261218_075334_8a94f9/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-014`](../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md) | [`run_20261215_053213_dd0913`](TASK-014/run_20261215_053213_dd0913/evaluation_report.md) ([json](TASK-014/run_20261215_053213_dd0913/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-014`](../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md) | [`run_20261218_075516_7bab1c`](TASK-014/run_20261218_075516_7bab1c/evaluation_report.md) ([json](TASK-014/run_20261218_075516_7bab1c/evaluation.json)) | `agent-alone` | `glm-5.4` | `False` | `completed` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-014`](../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md) | [`run_20261222_122658_8dee55`](TASK-014/run_20261222_122658_8dee55/evaluation_report.md) ([json](TASK-014/run_20261222_122658_8dee55/evaluation.json)) | `agent-alone` | `qwen4-35b` | `False` | `completed` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-014`](../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md) | [`run_20261222_130454_ebec41`](TASK-014/run_20261222_130454_ebec41/evaluation_report.md) ([json](TASK-014/run_20261222_130454_ebec41/evaluation.json)) | `agent-alone` | `inkling` | `True` | `completed` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-014`](../tasks/TASK-014-twilight-zone-remote-homolog-mining/task.md) | [`run_20261218_075502_037208`](TASK-014/run_20261218_075502_037208/evaluation_report.md) ([json](TASK-014/run_20261218_075502_037208/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `4.0` | `7.0` | `0.0` | `0.0` | `0.00` | `False` |

## Evaluation Provenance & Scoring Rubric

- **Evaluator:** Automated deterministic Tier-1 verifier ([auto_evaluate_run.py](../../../scripts/enzyme_eval/auto_evaluate_run.py)), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`).
- **Schema:** [evaluation.schema.json](../../../scripts/enzyme_eval/evaluation.schema.json) (JSON Schema Draft 2020-12; supports independent `null` values per [CONTRIBUTING.md](../../../CONTRIBUTING.md)).
- **Rubric version:** `four-stage-enzyme-auto-v1.0` — scores are computational verification judgments of saved evidence, not experimental wet-lab claims.
- **0–10 regression anchors:** `10.0` = full verified stage completion; `8.0` = strong verified execution with minor non-blocking gaps; `6.0` = substantive verified compute with partial domain/selection match; `3.0–4.0` = partial or incomplete execution; `0.0` = failed or blocked stage; `null` = stage could not be evaluated.
