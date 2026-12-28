# Status

| Task | Execution record | Evidence |
| --- | --- | --- |
| TASK-001 | [Completed computational execution](runs/TASK-001/RUN-RSI/run.json) | The agent submitted a ranking and report. The [evaluator review](results/TASK-001/RUN-RSI/benchmark-review.md) documents the unsupported brain-access interpretation and scoring caveats. |
| TASK-002 | [Completed as reported by the agent](runs/TASK-002/RUN-20261113-92fadb/run.json) | 390/397 candidates and both controls scored; seven candidates are platform-recorded docking failures. See the [evaluator review](results/TASK-002/RUN-20261113-92fadb/benchmark-review.md). |
| TASK-008 | [Completed computational run](runs/TASK-008/RUN-001/run.json) | Blind pan-SIK multi-objective lead optimization from MRT67307 (10 Boltzmann jobs: MCTS, `global_ic50`, Vina `8OKU`, `Property_Prediction`). Outcome rejected on audit (0/20 beat MRT67307 selectivity margin, 3 `[CH]` free radicals in Top-10, constant `Bioavailability=1.0` model bias). See [REPORT.md](results/TASK-008/RUN-001/REPORT.md) and [evaluation.json](results/TASK-008/RUN-001/evaluation.json). |

The migration checked layout, path references, file integrity, and SHA-256 matches between the recovered inputs and the original upload receipts. The run records link the captured submission settings and selected agent-side trace events. Experimental validation and the platform worker runtime remain unverified.
