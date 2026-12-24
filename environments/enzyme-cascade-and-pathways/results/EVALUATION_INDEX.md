# `enzyme-cascade-and-pathways` — Wave-1 Evaluation Index

All **9** packaged Wave-1 runs in `enzyme-cascade-and-pathways` evaluated under the repository's four-stage framework ([root README evaluation framework](../../../README.md#evaluation-framework)).

## Scores by run

| Task ID | Run ID | Approach | Model | Goal | Status | Hyp | Plan | Exec | Out | Reward | Verifier OK |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| [`TASK-001`](../tasks/TASK-001-ppk-mvk-atp-regeneration-cascade/task.md) | [`run_20261215_053443_ad3d3c`](TASK-001/run_20261215_053443_ad3d3c/evaluation_report.md) ([json](TASK-001/run_20261215_053443_ad3d3c/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `5.0` | `7.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-004`](../tasks/TASK-004-kred-gdh-microreactor-ode/task.md) | [`run_20261215_053213_7941fd`](TASK-004/run_20261215_053213_7941fd/evaluation_report.md) ([json](TASK-004/run_20261215_053213_7941fd/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `5.0` | `7.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-004`](../tasks/TASK-004-kred-gdh-microreactor-ode/task.md) | [`run_20261218_075519_a54bb8`](TASK-004/run_20261218_075519_a54bb8/evaluation_report.md) ([json](TASK-004/run_20261218_075519_a54bb8/evaluation.json)) | `agent-alone` | `glm-5.4` | `False` | `completed` | `5.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-004`](../tasks/TASK-004-kred-gdh-microreactor-ode/task.md) | [`run_20261222_122702_5dd5b8`](TASK-004/run_20261222_122702_5dd5b8/evaluation_report.md) ([json](TASK-004/run_20261222_122702_5dd5b8/evaluation.json)) | `agent-alone` | `qwen4-35b` | `False` | `completed` | `5.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-004`](../tasks/TASK-004-kred-gdh-microreactor-ode/task.md) | [`run_20261222_130458_c0fb08`](TASK-004/run_20261222_130458_c0fb08/evaluation_report.md) ([json](TASK-004/run_20261222_130458_c0fb08/evaluation.json)) | `agent-alone` | `inkling` | `True` | `completed` | `4.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-004`](../tasks/TASK-004-kred-gdh-microreactor-ode/task.md) | [`run_20261218_075506_052b5e`](TASK-004/run_20261218_075506_052b5e/evaluation_report.md) ([json](TASK-004/run_20261218_075506_052b5e/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `7.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |
| [`TASK-008`](../tasks/TASK-008-yeast-heme-proteome-flux-maximization/task.md) | [`run_20261215_053443_5438f1`](TASK-008/run_20261215_053443_5438f1/evaluation_report.md) ([json](TASK-008/run_20261215_053443_5438f1/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-008`](../tasks/TASK-008-yeast-heme-proteome-flux-maximization/task.md) | [`run_20261222_122649_f13964`](TASK-008/run_20261222_122649_f13964/evaluation_report.md) ([json](TASK-008/run_20261222_122649_f13964/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `5.0` | `6.0` | `8.0` | `0.0` | `0.00` | `False` |
| [`TASK-013`](../tasks/TASK-013-central-carbon-mdf-mg-uncertainty/task.md) | [`run_20261215_053443_979559`](TASK-013/run_20261215_053443_979559/evaluation_report.md) ([json](TASK-013/run_20261215_053443_979559/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `6.0` | `0.60` | `False` |

## Evaluation Provenance & Scoring Rubric

- **Evaluator:** Automated deterministic Tier-1 verifier ([auto_evaluate_run.py](../../../scripts/enzyme_eval/auto_evaluate_run.py)), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`).
- **Schema:** [evaluation.schema.json](../../../scripts/enzyme_eval/evaluation.schema.json) (JSON Schema Draft 2020-12; supports independent `null` values per [CONTRIBUTING.md](../../../CONTRIBUTING.md)).
- **Rubric version:** `four-stage-enzyme-auto-v1.0` — scores are computational verification judgments of saved evidence, not experimental wet-lab claims.
- **0–10 regression anchors:** `10.0` = full verified stage completion; `8.0` = strong verified execution with minor non-blocking gaps; `6.0` = substantive verified compute with partial domain/selection match; `3.0–4.0` = partial or incomplete execution; `0.0` = failed or blocked stage; `null` = stage could not be evaluated.
