# `scripts/enzyme_eval` — Automated Verifier & 4-Stage Evaluator

Shared, zero-dependency Python evaluation toolkit for all 5 enzyme environments (`enzyme-variant-optimization`, `Denovo-Enzyme-Design`, `enzyme-directed-evolution`, `enzyme-function-and-retrosynthesis`, `enzyme-cascade-and-pathways`).

## Components
- `contracts.py` — Strict `TaskManifest` (13-field contract), `VerificationResult`, and fixed-denominator `aggregate()` aligned with `feat/post-training-foundation`.
- `metrics.py` — Pure-Python *in silico* metrics (`spearman_rho`, `pearson_r`, `rmse`, `mae`, `r2_score`, `classification_metrics`, `auroc`, `ndcg_at_k`, `protected_positions_intact`).
- `verifier.py` — Deterministic Tier-1 verifier (`verify_run`) checking `provenance.json` SHA-256 integrity, `jobs.json` receipts, protected catalytic positions, and domain metrics.
- `auto_evaluate_run.py` — CLI and Python API emitting `evaluation.json`, `verification_result.json`, `evaluation_report.md`, and updated `provenance.json`.
- `test_enzyme_eval.py` — Unit tests covering all 99 `TaskManifest` files, fixed-denominator anti-cheating, metric calculators, and end-to-end run evaluation.

## Run Tests
```bash
python3 -m unittest scripts/enzyme_eval/test_enzyme_eval.py -v
```
