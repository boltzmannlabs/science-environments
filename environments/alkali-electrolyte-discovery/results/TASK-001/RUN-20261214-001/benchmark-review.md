# BM-001 — Reference-run review

This document is the benchmark review, not the structured machine-readable evaluation record referenced by `benchmark_review` in the provenance file. It records the comparison against the source investigation's own frozen screen and QC validation.

- Task ID `TASK-001`
- Run ID `RUN-20261214-001`
- [Benchmark protocol](../../../benchmark/definitions/BM-001/README.md)
- [Comprehensive report](artifacts/sha256-49cb6482482f3c33_gpt-6.2-sol_20261214T112210Z_run-20261214-001_gpt-6.2-sol_report-20261214.md)

| Comparison | Reference-run observation |
| --- | --- |
| Screening | 1,080,843 structurally valid molecules; 1,695 passed all three frozen criteria (pool A, actual source data); 131,515 failed; 947,633 unevaluated. |
| ML surrogates | GBM+Ridge trained on pool A (test MAE ΔHf 4.385 kcal/mol, GW HOMO 0.141 eV, GW LUMO 0.129 eV); ML predictions never entered the frozen primary screen. |
| High-accuracy validation | 11 of 1,695 passers QC-validated (CCSD(T)/cc-pVDZ atomization route, G4MP2 substitute); all negative ΔHf; benchmark MAE +7.33 kcal/mol (cc-pVTZ authoritative). |
| Solvation / coordination | 40/40 SMD rows computed; 8/9 coordination rows (1 no-donor); Li+ > Na+ > K+ binding trend confirmed. Geometry rigid, no full optimization. |
| GW spot-check | 6 computed of 7 reference rows (H2CO test failed on odd-electron geometry, disclosed); all candidates consistent with source values in order of magnitude. |
| Integrated ranking | AME-107098 and AME-029569 5/5 evidence; AME-093859 and AME-024876 4/5; rest 1–3/5. NOT practical electrolytes. |

The consolidated report reproduces the historical comparisons. The reported screening, validation, solvation, coordination, and ranking outcomes are computational.
