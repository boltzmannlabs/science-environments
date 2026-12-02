# Task 010 single-target run — 4g6j_H_L_A (human IL1B / canakinumab)

NEW end-to-end single-case run. Prior 75-case panel and benchmark recovery are historical and not aggregated here.

## Prospective selection
Common K=16 across seeds [42, 123, 7]; candidate set and generator-intrinsic ranking rule frozen at 2026-11-26T07:56:24.640877+00:00 before any evaluator scoring. Model-ranked top-1 = AB_123_s5 (AAR 0.45454545454545453). Independence test: CHECK — no native-reference metric used prospectively. Retrospective best-of-K is reported separately in metrics.json and is not a model-ranked result.

## Evaluation
Positive control native reconstruction: AAR=1.0, RMSD=2.1234436644350038e-07, epitope F1=1.0 — validates converter/evaluator. 16 candidates scored, 16 eligible, zero scoring errors. Fixed-native-backbone geometry (RMSD~2e-07 A, Fnat/DockQ~1.0) is by construction and is NOT independent structure-prediction evidence.

## Scope limits
Published MEAN/RAAD rows are whole-split (292) source-reported means with undeclared best-of-K; no case-matched comparator exists, so no superiority claim is made. Native recovery/pose agreement describes reconstruction, not experimental affinity. Public PDB exposure disclosed; native labels withheld from generator at run time; freeze is prospective for this run only.
