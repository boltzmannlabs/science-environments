# Status

| Task | Execution record | Evidence |
| --- | --- | --- |
| TASK-001 | [Completed computational execution](runs/TASK-001/RUN-RSI/run.json) | The agent submitted a ranking and report. The [evaluator review](results/TASK-001/RUN-RSI/benchmark-review.md) documents the unsupported brain-access interpretation and scoring caveats. |
| TASK-002 | [Completed as reported by the agent](runs/TASK-002/RUN-20261113-92fadb/run.json) | 390/397 candidates and both controls scored; seven candidates are platform-recorded docking failures. See the [evaluator review](results/TASK-002/RUN-20261113-92fadb/benchmark-review.md). |

| TASK-004 | [Completed computational execution (hard-negative baseline)](runs/TASK-004/RUN-001/run.json) | Blind dual SYK+HDAC6 lead-opt run audited against Mishra et al. (J. Med. Chem. 2026). See [REPORT.md](results/TASK-004/RUN-001/REPORT.md) and [evaluation.json](results/TASK-004/RUN-001/evaluation.json). |

The migration checked layout, path references, file integrity, and SHA-256 matches between the recovered inputs and the original upload receipts. The run records link the captured submission settings and selected agent-side trace events. Experimental validation and the platform worker runtime remain unverified.
