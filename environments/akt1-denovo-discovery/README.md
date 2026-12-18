# Environment: akt1-denovo-discovery

Independent, end-to-end computational de novo discovery of novel small-molecule
candidates with promising inhibitory potential against **human AKT1** (Protein
Kinase B alpha, ChEMBL **CHEMBL4282**).

- **Prepared by:** [Shravaniipagare](https://github.com/Shravaniipagare)
- **Source task ID:** `independent_akt1_denovo_discovery`
- **Repository-assigned task ID:** `TASK-001` (see
  [tasks/TASK-001-independent-akt1-denovo-molecular-discovery/task.md](tasks/TASK-001-independent-akt1-denovo-molecular-discovery/task.md))
- **Run:** `RUN-001` (executed 2026-12-15 → 2026-12-17)
- **Reference structure:** `environments/alkali-electrolyte-discovery`
  (boltzmannlabs/science-environments PR #256)
- **Branch:** `shravani-therapeutics`

## Layout

```
environments/akt1-denovo-discovery/
├── README.md                      (this file)
├── ENVIRONMENT_SPEC.md            identifiers, layout contract, evaluation framework, thresholds
├── MIGRATION.md                   original workspace → repository mapping and preservation policy
├── MODELS_AND_TOOLS.md            models, software, datasets used in the run
├── STATUS.md                      completed / partial / unperformed work
├── GITHUB_ISSUE.md                draft issue text (not yet posted; local only)
├── tasks/
│   ├── README.md
│   └── TASK-001-independent-akt1-denovo-molecular-discovery/
│       ├── task.md
│       └── execution-prompt.md    (preserved original task prompt, verbatim)
├── config/tasks/TASK-001.json
├── runs/TASK-001/RUN-001/
│   ├── run.json
│   └── input/manifest.json        (dataset hashes; datasets remain in the original workspace)
├── results/TASK-001/RUN-001/
│   ├── REPORT.md
│   ├── provenance.json
│   ├── evaluation.json            (owner-provided four-stage evaluation)
│   └── artifacts/                 (sha256-named copies of the run deliverables)
├── benchmark/definitions/BM-001/  (README.md, benchmark.yaml)
├── scripts/verify_archived_run.py
└── tests/test_verify_archived_run.py
```

## Status

Stages N1–N5 (reference retrieval, activity modelling, novelty, docking,
ranking) plus the docking validation and the eight-task gap-correction pass are
complete. Molecular dynamics was assessed but not performed (resource limits).
See [STATUS.md](STATUS.md) and the run
[REPORT.md](results/TASK-001/RUN-001/REPORT.md).

## Local-only notice

Per the owner's instruction, this environment was created **locally only** on
branch `shravani-therapeutics`: no commits, no pushes, no posted issue or PR.
`git status` shows these paths as untracked working-tree files. When the owner
approves publication, `GITHUB_ISSUE.md` contains the exact `gh issue create`
command.
