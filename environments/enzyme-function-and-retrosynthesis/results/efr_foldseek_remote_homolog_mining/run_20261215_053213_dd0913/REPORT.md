# Report: efr_foldseek_remote_homolog_mining

## Summary
Ran a Twilight-Zone remote-homolog enzyme mining workflow for query structure 1LYZ (hen egg-white lysozyme, 129 C-alpha atoms, CA-only). Fetched 6 public enzyme reference structures from RCSB PDB (253L, 254L, 2CDS, 1BVK, 3C82, 4DC4 — all title-filtered as lysozyme/enzyme structural matches from the RCSB search service). Computed contact-map Jaccard similarity (8.0 A cutoff) and Kabsch C-alpha RMSD per reference in-house (Biopython + NumPy).

## Key scope note (honest disclosure)
Foldseek is NOT installed in this environment; no Foldseek/structural-search job exists in the authorized Boltzmann or ToolUniverse catalogs (verified). Boltzmann enzyme-related tools (Genzyme, RFD3, Catalytic_Geometry, enz_prop_agent, etc.) are generation/property-prediction, not homology search, so submitting remote jobs was not the honest option. All structural similarity metrics are therefore computed locally and are best-effort, non-Foldseek metrics.

## Results (ranked by Jaccard, desc)

| Rank | PDB | Jaccard | RMSD (A) |
|------|-----|---------|----------|
| 1 | 2CDS | 0.914 | 0.53 |
| 2 | 4DC4 | 0.8957 | 1.04 |
| 3 | 1BVK | 0.8935 | 1.08 |
| 4 | 3C82 | 0.4163 | 16.13 |
| 5 | 254L | 0.4160 | 16.17 |
| 6 | 253L | 0.4147 | 16.16 |

All 6 references exceed the 0.20 homology threshold and were selected. Note: 253L/254L/3C82 are structurally distal to 1LYZ (Jaccard ~0.41, RMSD ~16 A) — they are "non-fold-identical" similarity to a comparable-fold enzyme, not high-confidence remote homologs. 2CDS/4DC4/1BVK are near-identical superpositions (RMSD ~0.5–1.1 A) consistent with near-duplicates of the same lysozyme fold.

## Selection
- 6 homologs selected (ranks 1–6), all with Jaccard >= 0.20.
- Primary metric: contact-map Jaccard. Secondary: Kabsch RMSD.
- Selection frozen in RUN_PLAN.json before outcome inspection.

## Split isolation
Held-out reference_data was NOT accessed. Public inputs only. 6 public structures from RCSB were used.

## Deliverables
- RUN_PLAN.json — frozen evaluation protocol
- observations.csv — 6 rows, columns id, y_pred, label_pred
- selection.csv — 6 selected candidate IDs with ranks
- selection_seal.json — sealed with input file SHA-256 hashes
- jobs.json — 3 jobs (fetch query, fetch refs, local analysis)
- usage.json — 3 tool invocations, 7 remote API calls
- provenance.json — per-file SHA-256

## Known limitations / unresolved gaps
- Foldseek was not available; metrics are non-Foldseek implementations. Jaccard/RMSD over truncated best-length alignment are best-effort, not a substitute for Foldseek/TM-align.
- No EC annotations were mapped (no held-out labels, no public EC search integration at query time) — out of scope of this task's honest limits.
- 253L/254L/3C82 are similar in size/activity-class but not identical folds; "homolog" label here is "structure-similar in 8.0 A contact-map space," not a curated EC-matched homolog.
- No held-out test labels consulted.
