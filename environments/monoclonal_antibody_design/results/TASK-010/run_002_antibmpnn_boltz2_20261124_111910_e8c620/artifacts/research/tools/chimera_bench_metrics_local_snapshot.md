# Local chimera-bench snapshot — evidence notes (tool scout, research_001)

Inspected: 2026-11-24 (read-only). No execution performed.

## Snapshot location and state

- Path: `/home/boltzmann10/NAGAJYOTHI/audited_benchmarks_20261109/chimera-bench`
- Not a git working tree (no `.git/`) — **commit identity cannot be verified against the
  task-pinned commit `c0ada2ff045e1622ef39e4a25db34724813f378a`** from the local copy alone.
- Upstream identity (source-reported): github.com/mansoor181/chimera-bench, MIT code / CC BY 4.0 data,
  arXiv 2603.13431 (TMLR 2026), Zenodo record 20598827 (chimera-bench-v1.0.zip, 878.6 MB,
  md5 f9c8d890f1a219ac60dec7b2184ed799), HuggingFace dataset `mansoorbaloch/chimera-bench`.

## Contents present locally

- `chimera_bench/` package: `metrics.py`, `evaluate.py`, `data.py`, `__init__.py`
  (compiled `__pycache__/…cpython-312.pyc` → previously imported under a Python 3.12 interpreter).
- `evaluation/contamination.py`, `converters/`, `data/`, `scripts/`, `tests/`, `notebooks/`
- `leaderboard.csv`, `environment.yml`, `pyproject.toml` (version 1.0.0), `sample_data/`
  (10 `complex_features/*.pt` samples + structures).
- **Absent:** `baselines/` directory (no retrained baseline weights), `results/`, full 2,922-complex
  dataset (only `sample_data/`).

## Metric implementations available in `chimera_bench/metrics.py`

`aar`, `caar`, `perplexity`, `kabsch_rmsd`, `tm_score`, `compute_ca_contacts`, `fnat`,
`interface_rmsd`, `dockq_score`, `compute_epitope_mask`, `epitope_metrics`, `count_liabilities`,
`pairwise_diversity`, `chimera_s`, `chimera_b`, `structural_diversity`, `novelty_score`,
`bootstrap_ci`.

Protocol notes from the source docs: annotation/paratope/CAAR contacts use the strict 4.5 A
heavy-atom cutoff; interface and epitope metrics use the CAPRI-style 8 A Cα cutoff computed
symmetrically on native and predicted structures.

## Leaderboard rows matching the task benchmark reference (epitope_group, H3)

| method | AAR | CAAR | RMSD | Fnat | DockQ | EpiF1 |
| --- | --- | --- | --- | --- | --- | --- |
| mean | 0.42±0.15 | 0.21±0.23 | 2.01±0.89 | 0.48±0.31 | 0.63±0.21 | 0.67±0.29 |
| raad | 0.38±0.13 | 0.21±0.23 | 1.95±0.87 | 0.49±0.30 | 0.64±0.21 | 0.67±0.27 |

These equal the values in the task benchmark folder
(`benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md`).

## Integrity digests (sha256, computed 2026-11-24)

- leaderboard.csv: `7df743417cb7e5b05e873ab5610c64095f39b1aeefaaf2eb02f62e345fa7ce8f`
- environment.yml: `e06e87fb570e9675dedd2f53285f15c9f691576fe4ae0552b137322981e71488`

## MEAN / RAAD availability (source-reported, not local)

- MEAN: github.com/THUNLP-MT/MEAN — paper checkpoint `checkpoints/ckpt/rabd_cdrh3_mean.ckpt`
  and ITA-finetuned `opt_cdrh3_mean.ckpt` provided upstream (RAbD-trained, not CHIMERA-retrained).
- RAAD: github.com/LirongWu/RAAD (relation-aware equivariant network).
- CHIMERA-retrained MEAN/RAAD weights are not present in the local snapshot (no `baselines/`).
- Local searches found **no MEAN/RAAD repos, weights or dedicated envs** on this host.
