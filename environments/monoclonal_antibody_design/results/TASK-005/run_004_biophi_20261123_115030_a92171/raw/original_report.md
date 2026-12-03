# Task005 benchmark recovery - run_001 (2026-11-26)

Scope: BM05-01/02 humanness endpoint on the frozen 7-arm panel; BM05-03/04 comparability label repairs. No E2 scope creep. No MD/SASA/generation re-run. Mut1 never regenerated or ranked.

## Executed
- BioPhi OASis 1.0.11, kabat/kabat, min-percent-subjects=10 (tool label 'relaxed'), DB gzip md5 28fa18135b3ef1710970f72b5953cbc5 reverified, 14 chain records / 7 arms, rc=0 under shared RAM lock. Output results/oasis_humanness.xlsx sha256 201476e683a6c4b8699bc22a2b63b3480ece5f53039b7b9941b2e718380803d7.
- Per-chain percentiles retained; conservative min of VH/VL used; paired delta vs CTRL-REF same run. See results/humanness_panel.csv.

## Comparability repairs
- BM05-03: paper L58D-Lys187 salt bridge = 50% GaMD occupancy; local Mut1 pose has A58(D)-C169(K) at 44.89 A (nearest Lys NZ 19.6 A). Study coordinates not deposited. Paper values source-reported only; local within-panel matched comparison preserved. not_comparable.
- BM05-04: local GBn2 300K short MD vs paper heated hMD 310-390K; local Man5GlcNAc2 proxy vs paper GlycoSHIELD poly-LacNAc. not_comparable_to_paper; 0.0 A2 E1 dSASA is a proxy-floor artifact, not biology.

## Boundaries
OASis percentile is a sequence-population descriptor, not experimental immunogenicity. Germline identity is orthogonal, not humanness. No paper reproduction claimed. Prior validated metrics preserved by hash reference.

Artifacts: results/{benchmark_comparison.csv, metrics.json, shortlist.csv, oasis_humanness.xlsx, oasis_receipt.json, humanness_panel.csv, comparability_labels.json}.
