# Label-exposure disclosure (Task19 run_001_subagent_20261129T105945Z)

Recorded at 2026-11-29T11:07:08Z from actual executed `date -u`.

During initial inventory of the downloaded `5a12_ang2_benchmarking_data.csv`, MAIN
printed the first few data rows of the raw CSV to inspect its schema and the
aggregate `binding_score` descriptive statistics (count 944, mean -0.0913,
std 0.0787, min -0.3416, max 0.3064). The printed rows included per-variant
`binding_score` values for approximately the first six rows, and the WT row's
score was printed during variant classification. Therefore this run is NOT
strictly blinded with respect to the held-out enrichment labels.

Mitigations applied:

1. All downstream scientific work uses `panel_unlabeled.csv` (SHA-256
   b827c61375759b273ac455ec0b1ccc1b65d192d8caf985fddf846d014e20c8ab), which
   contains ONLY sequence, row ID and mutation-class columns.
2. Held-out labels were moved to `evaluation_labels_QUARANTINED.csv` and are
   joined ONLY after scores, score direction, top-20 tie rule and the eligible
   evaluation population have been frozen in `panel_freeze.json` and the
   MAIN-owned stage manifest.
3. No specialist/research/scoring context receives any per-variant label value
   or the quarantine file. Research assignments receive task/benchmark paths
   and the unlabeled panel manifest hash only.
4. Score sign, transforms, eligible rows and method selection are frozen before
   any evaluation join and are NOT tuned on observed outcomes.
5. The frozen panel, labels and all generated scores/ranks are retained so the
   exact join and correlation can be independently recomputed.

MAIN records this honestly: the run is NOT claimed to have been strictly
blinded from first byte; label separation is enforced from the freeze point
forward.
