# Proteomics benchmark resources

Benchmark specifications and evaluation resources are separate from the execution outputs they score.

- `definitions/<task-folder>/README.md`: benchmark objective, input/reference identities, protocol, metrics, weights and limitations.
- `reference_data/<task-folder>/`: ground truth, synthetic metadata and sample-fault information where a separate reference asset exists. TASK-005-proteomics-end-to-end-mixed-proteome and TASK-007-proteomics-end-to-end-spike-in-low-abundance derive labels from their task inputs and have no placeholder reference directory.
- `evaluation/<task-folder>/`: preserved evaluators and task-specific reference-method helpers. Helpers remain beside their evaluator so existing imports resolve.
- [benchmark_registry.json](benchmark_registry.json): stable benchmark/task IDs and current resource checksums. Registry paths are relative to the environment root.
- [SCORING.md](SCORING.md): shared score interpretation and commands using the current folder layout.

Saved scores live under `../results/<task-folder>/<run-id>/evaluation/`, with run-level identity and provenance. They are historical execution outputs, not benchmark definitions or reference data.

## Definitions

| Benchmark | Task | Protocol |
| --- | --- | --- |
| BM-PROT-001 | TASK-001-proteomics-synthetic-imputation | [Definition](definitions/TASK-001-proteomics-synthetic-imputation/README.md) |
| BM-PROT-002 | TASK-002-proteomics-synthetic-normalization | [Definition](definitions/TASK-002-proteomics-synthetic-normalization/README.md) |
| BM-PROT-003 | TASK-003-proteomics-synthetic-differential-expression | [Definition](definitions/TASK-003-proteomics-synthetic-differential-expression/README.md) |
| BM-PROT-004 | TASK-004-proteomics-synthetic-protein-quantification | [Definition](definitions/TASK-004-proteomics-synthetic-protein-quantification/README.md) |
| BM-PROT-005 | TASK-005-proteomics-end-to-end-mixed-proteome | [Definition](definitions/TASK-005-proteomics-end-to-end-mixed-proteome/README.md) |
| BM-PROT-006 | TASK-006-proteomics-end-to-end-real-world-qc | [Definition](definitions/TASK-006-proteomics-end-to-end-real-world-qc/README.md) |
| BM-PROT-007 | TASK-007-proteomics-end-to-end-spike-in-low-abundance | [Definition](definitions/TASK-007-proteomics-end-to-end-spike-in-low-abundance/README.md) |

## Evidence and execution

These definitions organize existing protocols; they do not claim that benchmarks or experiments were rerun during migration. Evaluator and helper source bytes, reference bytes, scientific output filenames and saved report bytes are retained. Some historical evaluator docstrings show obsolete example paths; follow the current commands in the scoring guide.

Keep hidden reference assets, evaluators, and saved scores outside a task-solving agent's workspace when the task prohibits their use. Scores are task-specific weighted computational assessments and are not a universal measure of scientific validity.
