# Workflow: task_020_flab_antibody_developability_ranking / run_001_subagent_20261129T105945Z

Scientific objective: assess (never redesign) the 4,275 complete heavy/light paired sequences in the pinned FLAb Koenig 2017 G6.31 expression-enrichment CSV. Produce frozen zero-shot rankings and signed Pearson r, Spearman rho and Kendall tau-b versus the evaluator-only `fitness` label, with direct comparison to published ProGen2-Small.

## Input preparation
- Pinned source: FLAb commit e05e3f0135783ffb7de412df6a1467e7a0031911, `data/expression/koenig2017mutational_er_g6.csv` (1,093,769 bytes, sha256 7ec320e663f01f1bfeee9c62eb2520d602a11e3cf12d8ca93a714e89ccb48e4b). Actual count verified: 4,275 data rows, 4,275 unique complete pairs; source metadata's 4,276 is not authoritative.
- Scoring input `inputs/scoring_panel/panel_unlabeled.csv`: row_id, source_row, pair_hash, heavy, light ONLY. SHA-256 9fc30db0c1b3a6db17241599e45c6ec273a9823eb563d8867b3638952822ac46.
- Labels quarantined in `inputs/evaluation_labels/labels_restricted.csv` (SHA-256 7e8ccc92391a0c23e867e1385dd1ed20064b1420ec37d80d317487d1276a7146); no label column reaches the scorer or any research worker.
- Stable ID: `row_<5-digit source row>_<sha256(heavy|light)[:16]>`; source row numbering starts at 2 (header = row 1).

## Methods (frozen before label join, code/method_freeze.json)
1. G1 ProGen2-Small: FLAb pinned autoregressive token perplexity, heavy and light scored separately, mean = (H_ppl+L_ppl)/2, no GS linker, logits restricted to token ids 5..29 with one-token shift, seed 42, fp16 CUDA. Public checkpoint from HF `hugohrban/progen2-small` (public reproduction of the 151M model used by FLAb); adapter runtime compatibility repairs documented in code/ and report. Primary comparator anchor.
2. G2 ESM-2 150M: FLAb pinned `esm2_150M_score` masked pseudo-perplexity, separate chains averaged, fp32 CUDA. Distinct method family; no published Koenig G6 reference row.

## Stages and controls
- Readiness pilots (2 rows each): real finite per-chain perplexities for both methods; failed attempts retained in `results/.../raw/failed_attempts/`.
- Full panel: 9 deterministic 500-row shards per method under shared RAM->GPU locks, 2GiB reserve, measured admission, one heavy GPU job at a time; no unrelated process interference.
- Freeze: `code/freeze_ranks.py` builds frozen predictions and top-20 lists from scores only (no label file read) and records a hash manifest.
- Evaluation: `code/evaluate.py` joins frozen row IDs to restricted labels once, computes signed Pearson/Spearman/Kendall tau-b on identical matched rows, and reports paper-orientation as separately labelled -raw.
- Comparison: published ProGen2-Small (0.56/0.45/0.31) from benchmark reference and pinned upstream corr CSV (0.5616031881352544/0.44928031569009264/0.30744769422800594).

## Honest disclosure
MAIN inspected only task/benchmark prose and published aggregate reference values before dispatch; no source per-variant label was available or displayed before the freeze. Research workers received task/benchmark paths and hashes only. Any per-variant exposure occurs exclusively inside the evaluator after the frozen manifests exist.
