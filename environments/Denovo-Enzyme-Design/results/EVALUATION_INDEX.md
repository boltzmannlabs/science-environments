# `Denovo-Enzyme-Design` — Wave-1 Evaluation Index

All **12** packaged Wave-1 runs in `Denovo-Enzyme-Design` evaluated under the repository's four-stage framework ([root README evaluation framework](../../../README.md#evaluation-framework)).

## Scores by run

| Task ID | Run ID | Approach | Model | Goal | Status | Hyp | Plan | Exec | Out | Reward | Verifier OK |
|---|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| [`TASK-008`](../tasks/TASK-008-ame-catalytic-motif-scaffolding/task.md) | [`run_20261214_131642_f25d45`](TASK-008/run_20261214_131642_f25d45/evaluation_report.md) ([json](TASK-008/run_20261214_131642_f25d45/evaluation.json)) | `agent-alone` | `inkling` | `False` | `blocked` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-008`](../tasks/TASK-008-ame-catalytic-motif-scaffolding/task.md) | [`run_20261218_075346_9fa4d6`](TASK-008/run_20261218_075346_9fa4d6/evaluation_report.md) ([json](TASK-008/run_20261218_075346_9fa4d6/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `4.0` | `6.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-008`](../tasks/TASK-008-ame-catalytic-motif-scaffolding/task.md) | [`run_20261222_122632_3c1157`](TASK-008/run_20261222_122632_3c1157/evaluation_report.md) ([json](TASK-008/run_20261222_122632_3c1157/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-009`](../tasks/TASK-009-standardized-motif-scaffolding-novelty/task.md) | [`run_20261214_131642_efc352`](TASK-009/run_20261214_131642_efc352/evaluation_report.md) ([json](TASK-009/run_20261214_131642_efc352/evaluation.json)) | `agent-alone` | `inkling` | `False` | `partial` | `4.0` | `4.0` | `3.0` | `0.0` | `0.00` | `False` |
| [`TASK-011`](../tasks/TASK-011-active-site-ensemble-preorganization/task.md) | [`run_20261214_131642_c6e59d`](TASK-011/run_20261214_131642_c6e59d/evaluation_report.md) ([json](TASK-011/run_20261214_131642_c6e59d/evaluation.json)) | `agent-alone` | `inkling` | `False` | `partial` | `5.0` | `4.0` | `3.0` | `0.0` | `0.00` | `False` |
| [`TASK-011`](../tasks/TASK-011-active-site-ensemble-preorganization/task.md) | [`run_20261218_075513_60e380`](TASK-011/run_20261218_075513_60e380/evaluation_report.md) ([json](TASK-011/run_20261218_075513_60e380/evaluation.json)) | `agent-alone` | `glm-5.4` | `False` | `completed` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-011`](../tasks/TASK-011-active-site-ensemble-preorganization/task.md) | [`run_20261222_122653_04b512`](TASK-011/run_20261222_122653_04b512/evaluation_report.md) ([json](TASK-011/run_20261222_122653_04b512/evaluation.json)) | `agent-alone` | `qwen4-35b` | `False` | `completed` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-011`](../tasks/TASK-011-active-site-ensemble-preorganization/task.md) | [`run_20261222_130451_3a9bb4`](TASK-011/run_20261222_130451_3a9bb4/evaluation_report.md) ([json](TASK-011/run_20261222_130451_3a9bb4/evaluation.json)) | `agent-alone` | `inkling` | `True` | `completed` | `5.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-011`](../tasks/TASK-011-active-site-ensemble-preorganization/task.md) | [`run_20261218_075458_0b105d`](TASK-011/run_20261218_075458_0b105d/evaluation_report.md) ([json](TASK-011/run_20261218_075458_0b105d/evaluation.json)) | `agent-with-specialist` | `inkling` | `False` | `completed` | `4.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-014`](../tasks/TASK-014-sam-mtase-activation-barrier-evaluation/task.md) | [`run_20261214_131642_789122`](TASK-014/run_20261214_131642_789122/evaluation_report.md) ([json](TASK-014/run_20261214_131642_789122/evaluation.json)) | `agent-alone` | `inkling` | `False` | `blocked` | `4.0` | `7.0` | `0.0` | `0.0` | `0.00` | `False` |
| [`TASK-014`](../tasks/TASK-014-sam-mtase-activation-barrier-evaluation/task.md) | [`run_20261218_075349_b6b20b`](TASK-014/run_20261218_075349_b6b20b/evaluation_report.md) ([json](TASK-014/run_20261218_075349_b6b20b/evaluation.json)) | `agent-alone` | `inkling` | `False` | `completed` | `8.0` | `4.0` | `8.0` | `10.0` | `1.00` | `True` |
| [`TASK-016`](../tasks/TASK-016-zn-metallohydrolase-de-novo-design/task.md) | [`run_20261214_131642_33be91`](TASK-016/run_20261214_131642_33be91/evaluation_report.md) ([json](TASK-016/run_20261214_131642_33be91/evaluation.json)) | `agent-alone` | `inkling` | `False` | `blocked` | `4.0` | `4.0` | `0.0` | `0.0` | `0.00` | `False` |

## Evaluation Provenance & Scoring Rubric

- **Evaluator:** Automated deterministic Tier-1 verifier ([auto_evaluate_run.py](../../../scripts/enzyme_eval/auto_evaluate_run.py)), reviewed by Rajesh Chowdary (`Rajesh-Nimmalapudi`).
- **Schema:** [evaluation.schema.json](../../../scripts/enzyme_eval/evaluation.schema.json) (JSON Schema Draft 2020-12; supports independent `null` values per [CONTRIBUTING.md](../../../CONTRIBUTING.md)).
- **Rubric version:** `four-stage-enzyme-auto-v1.0` — scores are computational verification judgments of saved evidence, not experimental wet-lab claims.
- **0–10 regression anchors:** `10.0` = full verified stage completion; `8.0` = strong verified execution with minor non-blocking gaps; `6.0` = substantive verified compute with partial domain/selection match; `3.0–4.0` = partial or incomplete execution; `0.0` = failed or blocked stage; `null` = stage could not be evaluated.
