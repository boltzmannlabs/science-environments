# Benchmark Comparison — TASK-001 (RUN-20261203-001)

**Mode:** Reference reconstruction + Boltz-2 structure predictions.  
**Updated:** 2026-12-07 — 9 Boltz-2 structure prediction jobs completed.

## Nine benchmark pairs — published ΔGbind values

Published values from Bai et al. 2022 Table 5 (umbrella sampling / PMF). Boltz-2 provides structure predictions, not binding affinity.

| Construct | Antigen | Published ΔGbind (kcal/mol) | Boltz-2 pLDDT | Boltz-2 doc_id |
|---|---|---|---|---|
| Bsn1 | IL-23 | −13.5 | 83.4 | 6b16414d53fd646b9b79fcfa |
| Bsn3-1 | IL-23 | −15.0 | 82.3 | 6b1642ffa3ebe760abd8cffd |
| Bsn1 | TNF-α | −14.0 | 81.8 | 6b163f5d53fd646b9b79fc9b |
| Bsn2 | TNF-α | −13.0 | 82.2 | 6b164156a3ebe760abd8cf9c |
| Bsn3-1 | TNF-α | −35.0 | 83.1 | 6b164308c6a4dbe3fbcf115b |
| Bsn4 | TNF-α | −12.5 | 79.3 | 6b164581774c7c28d6a0eae0 |
| Bsn5 | TNF-α | −17.5 | 84.0 | 6b16458a53fd646b9b79fdf3 |
| Bsn6 | TNF-α | −21.0 | 85.3 | 6b16469ec6a4dbe3fbcf1236 |
| Bsn7 | TNF-α | −15.0 | 82.8 | 6b1646a60ad16cc086cefabf |

## Boltz-2 structure predictions

**All 9 complexes predicted successfully:**
- 7 constructs × TNF-alpha (binary complexes)
- 2 constructs × IL-23 (ternary: construct + p19 + p40)

**Confidence scores:** All constructs show good pLDDT (79.3–85.3). Bsn6+TNF highest (85.3), Bsn4+TNF lowest (79.3).

**Artifacts:** PDB files extracted to `runs/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/boltz2_results/`

## Source relationships

- Lowest Z-score/best predicted linker = flexible (GGGGS) with intermediate length (Bsn3-1).
- Bsn3-1 has the most negative TNF-α estimate (−35.0 kcal/mol) in the panel.
- Bsn3-1 also has the best IL-23 estimate (−15.0 vs Bsn1 −13.5).
- Boltz-2 structure confidence does not correlate with published PMF values (structural prediction ≠ binding affinity).

## Missing IL-23 combinations

Bsn2, Bsn4, Bsn5, Bsn6, Bsn7 × IL-23 are not available in the published panel (binary-complex structure unavailable/not reported).

## FoldX cross-reference (Table 6)

Source FoldX ΔG values reported: Bsn1-IL-23 −9.25, Bsn3-1-IL23 −10.54, Bsn1-TNF-α −7.37, Bsn2-TNF-α −12.28, Bsn3-1-TNF-α −15.74, Bsn4-TNF-α −14.12, Bsn5-TNF-α −10.47, Bsn6-TNF-α −11.19, Bsn7-TNF-α −10.49.

## Comparability classification

All published pairs: RELATED_BASELINE (source observations; not a re-computed matched comparison). Boltz-2 provides 3D structure predictions for interface analysis, not ΔGbind values. No new computed ΔGbind values are claimed.
