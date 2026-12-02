# Final deliverable audit — task_003 (run sa-0-9ac55c76, reviewer sa-0-f0bcca5a, 2026-11-20)

Verdicts: **6 confirmed, 1 corrected, 1 unverifiable** — 0 blockers, 2 major, 2 minor.

## Check results

| Check | Verdict | Evidence (direct inspection) |
|---|---|---|
| (a) designed_sequences.fasta | confirmed | 82 records × 164 headers (VH+VL, `|chain|workflow` labels), 82 unique pairs, canonical AAs only, 0 comparators. FR byte-identity vs Table 1 (`derived_sequences_and_analysis.json` FR-H1..H4/L1..L4) verified on ALL 82 records — 0 violations (spot: W1_cand_s01/s16, W2_007/008, w3_diffab_001/013). |
| (b) metrics.json | confirmed | Parses; 82 entries with workflow+label; 46 cap-pool full-metric, 36 non-cap with explicit "no structure prediction" status; boltz2 "not_run" on non-shortlist; AAR absent (correct, no W2 AAR); no experimental values on candidates; seeds in protocol (per-seed ipTM via provenance CSV). Minor: seeds are protocol-level, not per-entry. |
| (c) shortlist.csv | confirmed | 10 rows; lanes 3/4/3 (≤4 cap ok); 0 comparators; 0 liability flags. Spot-check 3 rows: ipTM/overlap/pLDDT byte-identical to ev_protenix_scores.csv + ev_iface.csv. |
| (d) benchmark_comparison.csv | confirmed | 99 rows = 92 candidate_individual (ipTM+overlap only) + 3 comparator + 4 panel_aggregate (AUROC 0.76, EF1% 7.41, AUC 0.95, AAR 0.317), all labelled. Zero AUROC/EF/AUC/AAR on candidate rows. 81.6 nM appears only on comparator_H965 published_KD row with "NOT measured for any candidate here". |
| (e) report.md | **corrected** | Competition-hypothesis wording, computational/experimental distinction, Bolt2 discordance (18/45), no-affinity-claim framing, H965-as-matched-confidence all present. Two defects below. |
| (f) traceability | confirmed | w3_diffab_013 (0.8012/0.2308) and W2_008 (0.7944/0.1538) trace byte-exact to ev_protenix_scores.csv rows 43/21 and ev_iface.csv rows 43/21; Bolt2 values match ev_boltz2_summary.json. |
| (g) freeze before inspection | **unverifiable** (minor) | Freeze 21:00:48Z recorded consistently in 3 artifacts; aggregation outputs (23:53–23:54) postdate it. But earliest raw per-pose confidence JSONs (W1_cand_s01 seed_101, 20:57:31) predate the freeze by ~3 min — file mtimes cannot prove they were not read; claim rests on process discipline. |

## Defects to fix (EDIT NOTHING done by reviewer, per instructions)

1. **MAJOR — runs/report.md line 18**: "all exceed D12's" is **false** — w3_diffab_000 (0.6080) and w3_diffab_017 (0.6115) are below D12's 0.6184; correct figure is 44/46.
2. **MAJOR — runs/report.md, Limitations**: W2 Gly/Ser-rich CDR caveat missing (exists only in runs/W2_igdesign/w2_summary.json line 39); 4 W2 shortlisted candidates carry this developability caveat and the final report must disclose it.
3. Minor — metrics.json seeds are protocol-level, not per-candidate fields.
4. Minor — freeze non-inspection is consistent with artifact ordering but not provable from file evidence alone.

## Fitness

Bundle is **fit to return as the final task_003 deliverable after the two report.md text corrections** (D12 sentence line 18; W2 Gly/Ser limitation bullet). Data deliverables and EV evidence are internally consistent, frozen-rule compliant, and fully traceable; nothing fabricated; no blockers.

Artifacts: runs/EVAL/final_review.json (this file's structured twin), final_review.md.
