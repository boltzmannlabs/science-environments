# Metalloenzyme Optimization

Standardized scientific environment for designing and optimizing metalloenzymes while explicitly enforcing metal identity, stoichiometry, oxidation/spin states, coordination geometry, and fail-closed physical validation gates.

Read [`ENVIRONMENT_SPEC.md`](ENVIRONMENT_SPEC.md) for the environment contract, [`STATUS.md`](STATUS.md) for current maturity, and [`MODELS_AND_TOOLS.md`](MODELS_AND_TOOLS.md) for verified model/tool provenance.

## Directory layout

```text
metalloenzyme-optimization/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── config/
│   ├── README.md
│   └── tasks/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73.json
│                  TASK-005/run_001_tyrosinase_ddg_20261208.json
├── tasks/
│   ├── README.md
│   ├── TASK-001-multicopper-laccase-turnover-optimization/task.md
│   ├── TASK-002-polyethylene-laccase-fusion-optimization/task.md
│   ├── TASK-003-cobalt-nitrile-hydratase-thermostability/task.md
│   ├── TASK-004-zinc-carbonic-anhydrase-stability/task.md
│   └── TASK-005-binuclear-copper-tyrosinase-thermostability/task.md
├── runs/
│   ├── README.md
│   ├── TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/
│   ├── TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/
│   ├── TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/
│   ├── TASK-004/run_001_ca_zn_ddg_20261208_1330/
│   └── TASK-005/run_001_tyrosinase_ddg_20261208/
├── results/
│   ├── README.md
│   └── TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/
│       ├── REPORT.md
│       ├── provenance.json
│       ├── evaluation.json
│       └── artifacts/
│   └── TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/
│       ├── REPORT.md
│       ├── provenance.json
│       ├── task002_all_results.csv
│       ├── fusion_ranking.json
│       ├── final_candidates.fasta
│       └── raw/ (predicted_structures/, SUBS results CSVs, job zip/receipt)
│   └── TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/
│       ├── report.md, metrics.json, shortlist.csv, variant_manifest.csv
│       ├── designed_sequences.fasta
│       ├── Q7SID2.fasta, Q7SID3.fasta
│       ├── benchmark_comparison.csv
│       ├── raw/ (thermompnn_out CSVs, parsed outputs, docking logs)
│       └── structures/
│   └── TASK-004/run_001_ca_zn_ddg_20261208_1330/
│       ├── report.md, metrics.json, shortlist.csv, doubles_rank.csv,
│       ├── variant_manifest.csv, parent_scan_full.csv, benchmark_comparison.csv,
│       ├── ddg_screen_results.json, designed_sequences.fasta, parent_inputs.json
│       ├── raw/ (thermompnn/agent raw outputs, mutations_*.csv, native_*.log)
│       └── structures/ (renumbered PDB + residue_map.csv)
│   └── TASK-005/run_001_tyrosinase_ddg_20261208/
│       ├── report.md, metrics.json, parent_inputs.json, evaluation.json
│       ├── shortlist.csv, variant_manifest.csv, designed_sequences.fasta
│       ├── benchmark_comparison.csv
│       ├── raw/ (ThermoMPNN CSVs + job receipt + zip)
│       ├── structures/ (2ZWD holo, metallated parent, residue maps)
│       └── scripts/ (step1-7)
└── benchmark/
    ├── README.md
    ├── definitions/TASK-001.md, TASK-002.md, TASK-003.md, TASK-004.md, TASK-005.md
    ├── reference_data/TASK-001/, TASK-002/, TASK-003/, TASK-004/, TASK-005/
    └── evaluation/TASK-001/, TASK-002/, TASK-003/, TASK-004/, TASK-005/
```

## Task catalogue

| Task ID | Objective | Execution status | Results |
| --- | --- | --- | --- |
| [`TASK-001`](tasks/TASK-001-multicopper-laccase-turnover-optimization/task.md) | Multicopper laccase (`baLAC`) ABTS turnover optimization | `partial` (stopped at WT TNC gate) | [REPORT.md](results/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/REPORT.md) · [evaluation.json](results/TASK-001/run_001_balac_screen_qmmm_20261201_093751_5f2f73/evaluation.json) · [comparison](benchmark/evaluation/TASK-001/comparisons/agent_scientist_vs_reference.md) |
| [`TASK-002`](tasks/TASK-002-polyethylene-laccase-fusion-optimization/task.md) | Polyethylene-degrading laccase fusion optimization | `completed` (75/75 structures; 24 eligible CEI-based fusions; no affinity/kcat claims) | [REPORT.md](results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/REPORT.md) · [fusion_ranking.json](results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/artifacts/art086_boltzmann_20261210T164431Z_pe-cbm1_pe-laccase-cbm1_fusion_ranking.json) · [final_candidates.fasta](results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/artifacts/art085_boltzmann_20261210T164447Z_pe-cbm1_pe-laccase-cbm1_final_candidates.fasta) · [benchmark comparison](benchmark/evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md) |
| [`TASK-003`](tasks/TASK-003-cobalt-nitrile-hydratase-thermostability/task.md) | Cobalt nitrile hydratase thermostability | `completed` (15 single-substitution screen; 7 stabilizing; vacuous docking) | [report.md](results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/REPORT.md) · [metrics.json](results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/metrics.json) · [shortlist.csv](results/TASK-003/run_001_co_nitrile_hydratase_thermostability_20261208_131625/shortlist.csv) · [benchmark comparison](benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md) |
| [`TASK-004`](tasks/TASK-004-zinc-carbonic-anhydrase-stability/task.md) | Zinc carbonic anhydrase stability | `completed` (single + epistatic double screen; 41 eligible singles; best PA183L:GA184C) | [report.md](results/TASK-004/run_001_ca_zn_ddg_20261208_1330/REPORT.md) · [metrics.json](results/TASK-004/run_001_ca_zn_ddg_20261208_1330/metrics.json) · [shortlist.csv](results/TASK-004/run_001_ca_zn_ddg_20261208_1330/shortlist.csv) · [benchmark comparison](benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md) |
| [`TASK-005`](tasks/TASK-005-binuclear-copper-tyrosinase-thermostability/task.md) | Binuclear copper tyrosinase thermostability | `completed` (single-substitution screen; 20 eligible candidates; no decisive winner) | [report.md](results/TASK-005/run_001_tyrosinase_ddg_20261208/REPORT.md) · [evaluation.json](results/TASK-005/run_001_tyrosinase_ddg_20261208/evaluation.json) · [metrics.json](results/TASK-005/run_001_tyrosinase_ddg_20261208/metrics.json) · [shortlist.csv](results/TASK-005/run_001_tyrosinase_ddg_20261208/shortlist.csv) · [benchmark comparison](benchmark/evaluation/TASK-005/comparisons/agent_scientist_vs_reference.md) |

## Figures

Pre-computed result figures for the completed tasks:
- [`assets/TASK-001_folding_ddg.png`](assets/TASK-001_folding_ddg.png) — TASK-001 folding ΔΔG by candidate (structural predictions only; no MD/chemistry validation).
- [`assets/TASK-002_top10_ranking.png`](assets/TASK-002_top10_ranking.png) — Top 10 PE-laccase × CBM1 fusions (structural ranking, CEI66207.1 core).
- [`assets/TASK-003_stability_ranking.png`](assets/TASK-003_stability_ranking.png) — Top 10 Co-type nitrile hydratase substitutions by ThermoMPNN ΔΔG.
- [`assets/TASK-004_ddg_screen.png`](assets/TASK-004_ddg_screen.png) — TASK-004 top stabilizing singles and best epistatic doubles (ΔΔG).
- [`assets/TASK-005_ddg_screen.png`](assets/TASK-005_ddg_screen.png) — TASK-005 top single-substitution candidates (N244 buried-core; 3-replicate mean ± SD).
