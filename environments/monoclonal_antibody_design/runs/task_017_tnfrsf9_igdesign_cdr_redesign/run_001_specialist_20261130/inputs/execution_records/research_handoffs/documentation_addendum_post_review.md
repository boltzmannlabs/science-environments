# Documentation addendum — post-review narrative correction

The fresh post-correction result review (leaf `research/result_review_leaf_post_correction_task17.json`, native receipt `sa-0-2747080d`, sha256 `90d1ce1346920fce0cc7375b283d11708f4f21d962dfdf16ec26fb94f6b90c06`) passed all scientific checks and closed the prior structural-attribution warning. It noted one non-scientific narrative typo: `report.md` section 3.2 listed hcdr123 rank3 mutations as 4 while `shortlist.csv` and the FASTA both give 5.

MAIN corrected that single cell to 5 in both `results/tnfrsf9_results/report.md` and the canonical `tnfrsf9_results/report.md`. No measured value, sequence, metric, unit, control, candidate join or limitation changed. The corrected report hash is `sha256 6a66058c35f83b8a7bbc76b008d8d3f508f808890ff2e070e9280096a1cc6947`; the pre-correction reviewed report hash is archived at `.execution/history/19d3135459ec41a38290d0673f445ca9/3-report.md` with sha256 `d8367870ef36e41287621d35490b65fde6c1d3f28d76fefd825a440e93b6b948`.

Disposition: traceability-only documentation correction; `accept_with_notes` is appropriate and no stage revalidation or scientific re-execution was required by the review.
