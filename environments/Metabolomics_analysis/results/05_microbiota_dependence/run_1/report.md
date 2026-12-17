# Task 5 — Is the probiotic effect microbiota-dependent?

## Data
Source: MetaboLights MTBLS15531 (local snapshot in `inputs/`).
- MAFs: `m_MTBLS15531_LC-MS_negative_reverse-phase_v2_maf.tsv` (1505 features) and `m_MTBLS15531_LC-MS_positive_reverse-phase_v2_maf.tsv` (2358 features), one row per ion-mode feature with one abundance column per sample (log10-transformed sum-normalized intensities, 80% rule + RSD > 30% QC exclusion already applied during curation upstream).
- Samples: 5 experimental groups (NC, R, RB, ABX-R, ABX-RB), 4 mice per group, plus 4 pooled QC samples (QC01–QC04). QC samples were excluded from all statistics (only the 20 experimental samples were used).
- Two ion modes analyzed separately; features are identified by (ion_mode, database_identifier, metabolite_identification). A small number of database identifiers appear in both ion modes, but each ion-mode feature is treated as a distinct feature.

## Method
For each comparison, features were restricted to the 8 samples involved (4 treatment + 4 control).
1. Per-feature centered/scaled abundance (mean-center per row across the 8 samples, divide by the row SD).
2. Single-component OPLS-DA (Wold/Eriksson) VIP: standard single-component formula
   VIP_j = sqrt( p * (w_j * S_j)^2 / sum_i (x_ij t_i)^2 ), where t are OPLS-DA scores, w is the first-component loading vector, p is the number of features, S is the loading-score correlation. (Computed manually in Python; `ropls`/`mixOmics` were not available in the environment.)
3. Welch two-sample t-test (treatment vs control) for p-values. Log2 fold change reported as log2(10) * (mean_treatment − mean_control) on the log10 abundances (i.e., log2 ratio of geometric means).
4. Direction: `up` if mean_treatment > mean_control, `down` if <, else `flat` (no flat cases observed).
5. Significant: VIP > 1 AND p < 0.05 (no multiple-testing adjustment applied; see Assumptions).

Comparisons:
- A: rivaroxaban + LCB (RB1–RB4) vs rivaroxaban (R01–R04) — intact microbiota.
- B: antibiotic pretreatment + rivaroxaban + LCB (ABX-RB1–ABX-RB4) vs antibiotic pretreatment + rivaroxaban (ABX-R1–ABX-R4) — microbiota depleted.

## Outputs
`outputs/comparison_A.csv`, `outputs/comparison_B.csv` — significant features (VIP > 1 & p < 0.05) with metabolite, database_identifier, log2_fold_change, p_value, vip, direction.
`outputs/classification.csv` — metabolite, direction_A, direction_B, category, for every feature significant in at least one comparison.
`results/run_log.md` — hypothesis log and workflow.

## Results
Comparison A: 802 significant features (negative mode 297, positive mode 505).
Comparison B: 554 significant features (negative mode 256, positive mode 298).
Union of significant features: 1245.

### Classification
| Category | Count |
|----------|-------|
| microbiota_dependent (A only) | 691 |
| shared (both, same direction) | 35 |
| antibiotic_only (B only) | 443 |
| discordant (both, opposite direction) | 76 |

Breakdown by ion mode:
| Category | Negative | Positive |
|----------|----------|----------|
| microbiota_dependent | 248 | 443 |
| shared | 22 | 13 |
| antibiotic_only | 207 | 236 |
| discordant | 27 | 49 |

## Interpretation
The majority of LCB-induced metabolite changes (microbiota_dependent: 691 features, ~55% of the union) depend on an intact gut microbiota, consistent with the hypothesis that live combined Bifidobacterium acts indirectly via the resident gut microbiota rather than via a direct interaction with the host intestinal epithelium. Only 35 features (~3%) are shared across both settings with the same direction, and 76 are discordant. The 443 antibiotic_only features are observed in the microbiota-depleted setting but not in the intact-microbiota setting, indicating that some of the LCB effects in the antibiotic-treated group arise via microbiota-independent mechanisms (e.g., direct effect of the probiotic on the host or an antibiotic-mediated change in the fecal metabolite pool). The discordant category is also notable: features whose direction reverses when the microbiota is disrupted, suggesting context-dependent effects (e.g., adaptive changes in metabolite pools). In absolute terms, the dominant pattern is that most LCB-induced metabolite changes are microbiota-dependent.

## Assumptions
1. OPLS-DA VIP was computed by hand (single-component Wold/Eriksson formula) rather than via the standard `ropls` package, which was unavailable. Results should be consistent with ropls for the standard single-component case, but small numerical differences are possible.
2. VIP > 1 and p < 0.05 without multiple-testing correction — this is what the task specifies; p-values are unadjusted.
3. Features are identified by (ion_mode, database_identifier, metabolite_identification); the same database identifier appearing in both ion modes (e.g., C04438, C00195, C00157, C00641) is treated as distinct features and analyzed separately.
4. Features with missing values in any of the 8 samples involved were dropped (none were found in this dataset).
5. QC, blank and pooled samples (QC01–QC04) were excluded from all statistics (only NC/R/RB/ABX-R/ABX-RB were used).
6. NC samples (normal control) were not used in the comparisons as specified.
7. The data were log10-transformed upstream (per the curation protocol); we used them as-is. Log2 fold change in the output is log2(10) * (mean_log10_treatment − mean_log10_control), i.e., log2 of the geometric mean ratio.
8. Metabolite IDs with duplicates within one ion mode (e.g., C00157 Pov-pc vs 1-Palmitoyl-2-glutaryl-sn-glycero-3-phosphocholine) are treated as distinct features because they have different metabolite_identification labels.
