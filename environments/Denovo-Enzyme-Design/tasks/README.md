# De novo enzyme-design tasks

This directory contains stable scientific task definitions. Each task has a unique `TASK-###` identifier, a descriptive directory, and a standard `task.md` definition. Execution records and outputs belong under `runs/` and `results/`, not in task directories.

## Task catalogue

| Task | Objective | Benchmark definition |
| --- | --- | --- |
| [TASK-001 — RFdiffusion2 retroaldolase](TASK-001-rfdiffusion2-retroaldolase/task.md) | Design and assess retroaldolase candidates around the supplied active-site motif. | [TASK-001](../benchmark/definitions/TASK-001.md) |
| [TASK-002 — RFdiffusion2 cysteine hydrolase](TASK-002-rfdiffusion2-cysteine-hydrolase/task.md) | Design and assess cysteine-hydrolase candidates. | [TASK-002](../benchmark/definitions/TASK-002.md) |
| [TASK-003 — Serine hydrolases](TASK-003-serine-hydrolases/task.md) | Design and assess serine-hydrolase candidates. | [TASK-003](../benchmark/definitions/TASK-003.md) |
| [TASK-004 — Riff-Diff retroaldolases](TASK-004-riff-diff-retroaldolases/task.md) | Scaffold and assess retroaldolase catalytic arrays. | [TASK-004](../benchmark/definitions/TASK-004.md) |
| [TASK-005 — Riff-Diff MBHases](TASK-005-riff-diff-mbhases/task.md) | Scaffold and assess Morita–Baylis–Hillmanase catalytic arrays. | [TASK-005](../benchmark/definitions/TASK-005.md) |
| [TASK-006 — Kemp eliminases](TASK-006-kemp-eliminases/task.md) | Assess substrate retention, productive orientation and reaction profiles. | [TASK-006](../benchmark/definitions/TASK-006.md) |
| [TASK-007 — Kemp QM/MM](TASK-007-kemp-qmmm/task.md) | Assess Kemp-elimination reaction free-energy surfaces. | [TASK-007](../benchmark/definitions/TASK-007.md) |

## Retired publication-file review

The eight former flat publication-oriented task files were reviewed before removal. Seven described the same scientific cases as the canonical catalogue and their publication links, source datasets, numerical reference points, method-reproduction safeguards, and experimental/computational distinctions are retained in the corresponding `task.md` files. The identifier offset is recorded here so the deletion cannot be mistaken for deletion of seven scientific cases.

| Retired file | Canonical disposition |
| --- | --- |
| `task_001_ame.md` | Separate 41-case AME benchmark, intentionally not represented as a canonical execution task. Its relevant benchmark definitions and the boundary against retroaldolase campaign settings are retained in `TASK-001`; a full AME reproduction requires a future separately reviewed task. |
| `task_002_rfdiffusion2_retroaldolase.md` | Requirements and sources retained in `TASK-001-rfdiffusion2-retroaldolase/task.md`. |
| `task_003_rfdiffusion2_cysteine_hydrolase.md` | Requirements and sources retained in `TASK-002-rfdiffusion2-cysteine-hydrolase/task.md`. |
| `task_004_serine_hydrolases.md` | Requirements and sources retained in `TASK-003-serine-hydrolases/task.md`. |
| `task_005_riff_diff_retroaldolases.md` | Requirements and sources retained in `TASK-004-riff-diff-retroaldolases/task.md`. |
| `task_006_riff_diff_mbhases.md` | Requirements and sources retained in `TASK-005-riff-diff-mbhases/task.md`. |
| `task_007_kemp_eliminases.md` | Requirements and sources retained in `TASK-006-kemp-eliminases/task.md`. |
| `task_008_kemp_qmmm.md` | Requirements and sources retained in `TASK-007-kemp-qmmm/task.md`. |

This migration does not treat publication activity measurements as design acceptance criteria, substitute AME settings into campaign tasks, pool chemically different cohorts, or convert missing source baselines into assumed values.

## Execution organization

For every execution, use the same stable task identifier throughout:

```text
runs/<task-id>/<run-id>/
results/<task-id>/<run-id>/
```

The task defines what must be done. Shared and task-specific configuration defines how it is done. A run records an execution, and its corresponding result directory stores the produced evidence and outputs.

Filenames listed in a task's expected-output section are logical output names. Newly generated scientific artifacts must use the repository's mandatory artifact filename convention, with the logical and stored names connected in result provenance.

Use the [environment specification](../ENVIRONMENT_SPEC.md), [model and tool inventory](../MODELS_AND_TOOLS.md), [runtime contracts](../src/CONTRACTS.md), and root repository contribution guidance when preparing a run.

## Added Tasks (2026-12-10 Scaling Expansion)

| Task ID | Task Spec | Size | Verifier | Title |
|---|---|---:|---|---|
| `TASK-008` | [TASK-008-ame-catalytic-motif-scaffolding](TASK-008-ame-catalytic-motif-scaffolding/task.md) | `S` | `deterministic_python` | Atom-Level Theozyme Scaffolding on the AME Benchmark |
| `TASK-009` | [TASK-009-standardized-motif-scaffolding-novelty](TASK-009-standardized-motif-scaffolding-novelty/task.md) | `S` | `deterministic_python` | Standardized 30-Case Motif Scaffolding & an appropriate computational tool Novelty |
| `TASK-010` | [TASK-010-petase-catalytic-triad-scaffolding](TASK-010-petase-catalytic-triad-scaffolding/task.md) | `S` | `deterministic_python` | Multimodal Catalytic-Triad Scaffolding for PETase / α/β-Hydrolases |
| `TASK-011` | [TASK-011-active-site-ensemble-preorganization](TASK-011-active-site-ensemble-preorganization/task.md) | `S` | `deterministic_python` | Atomistic Conformational Ensemble & Active-Site Preorganization Screening |
| `TASK-012` | [TASK-012-substrate-conditioned-backbone-design](TASK-012-substrate-conditioned-backbone-design/task.md) | `M` | `hybrid_python_plus_judge` | Substrate-Conditioned Enzyme Backbone Generation on EnzyBind / EnzyBench |
| `TASK-013` | [TASK-013-nac-electric-field-md-screening](TASK-013-nac-electric-field-md-screening/task.md) | `M` | `hybrid_python_plus_judge` | Near-Attack Conformation, Bürgi–Dunitz Geometry & Local Electric Field Screening (MD + an appropriate computational tool) |
| `TASK-014` | [TASK-014-sam-mtase-activation-barrier-evaluation](TASK-014-sam-mtase-activation-barrier-evaluation/task.md) | `M` | `deterministic_python` | Electrostatics-Aware Reactive NNP Activation Barrier Evaluation |
| `TASK-015` | [TASK-015-diels-alderase-transition-state-pocket](TASK-015-diels-alderase-transition-state-pocket/task.md) | `M` | `hybrid_python_plus_judge` | Whole-Enzyme MLFF Transition-State & Stereoselectivity Profiling on Diels–Alderases |
| `TASK-016` | [TASK-016-zn-metallohydrolase-de-novo-design](TASK-016-zn-metallohydrolase-de-novo-design/task.md) | `L` | `hybrid_python_plus_judge` | End-to-End De Novo Zinc Metallohydrolase Design |
| `TASK-017` | [TASK-017-cofactor-free-luciferase-pocket-design](TASK-017-cofactor-free-luciferase-pocket-design/task.md) | `L` | `hybrid_python_plus_judge` | End-to-End De Novo Cofactor-Free Luciferase Design (DTZ) |
