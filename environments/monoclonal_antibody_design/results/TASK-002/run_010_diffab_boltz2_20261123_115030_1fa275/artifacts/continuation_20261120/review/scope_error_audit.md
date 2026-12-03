# Scope error audit — task_002 CDR-identity "novelty band"

**Label (exact):** PROTOCOL SCOPE ERROR — task-defined gate misderived from a cohort aggregate.

- Campaign: fresh_mab_campaign_20261120T071458Z
- Task: task_002_pdl1_epitope_targeted_scfv_design
- Phase: continuation-research-review-20261120
- Analyst role: monoclonal-benchmark-analyst (analysis only; no scientific execution)
- Audit type: user-directed labeling correction — prospective protocol only; no completed-work gate is changed retroactively.

## 1. What was misderived

The P0 frozen manifest pre-registered a candidate **eligibility gate**:

> `stage_manifest_P0.json`, line 39 (selection_rule_preregistered):
> `"novelty_band": "CDR identity vs H5 (id35tl.py, all six CDRs, strict) in [40%, <52%) labeled task-defined"`

and the results README reported campaign outcome against it as eligibility:

> `pdl1_results/README.md`, line 5:
> `"NEGATIVE results (honest): no candidate meets the pre-registered CDR-identity band [0.40,0.52) vs H5 (all 0.02-0.24)"`

The band bounds replicate the published Germinal **cohort aggregate**, not a per-candidate criterion:

> Benchmark `reference.md`, line 16:
> `| CDR identity to known sequences | Approximately 40%; <52% | Reported scFv novelty analysis across the PD-L1/IL3 design context; not an H5-specific score. |`

The pre-execution benchmark evidence file had already flagged exactly this misassignment:

> `research/w_benchmark_evidence.md`, lines 82–86 ("Not valid"):
> "Assigning the ~40%/<52% cohort aggregate to any individual new molecule; if the campaign adopts a \"[~40%, <52%) CDR identity vs H5\" novelty band, it must be labeled a task-defined rule inspired by the study aggregate, not a published per-candidate criterion (the task framing \"floor/ceiling vs H5\" is a reinterpretation of a dataset-level number)."

> `research/w_benchmark_evidence.md`, lines 130–131 (benchmark_comparison.csv scope rule):
> "Published aggregate rows (470, 48, ~40%/<52%, IS≤0.2) must never appear as thresholds on per-candidate rows."

The authoritative task file likewise assigns novelty a **reporting** role, not a gate:

> Task file `task_002_pdl1_epitope_targeted_scfv_design.md`, line 32:
> `| Novelty and liabilities | CDR identity, interface similarity, sequence liabilities | Report comparator database and search scope; novelty alone does not prove binding. |`

> Benchmark `reference.md`, line 26:
> `| New candidates | ... | Use a frozen evaluation protocol; campaign counts do not supply acceptance thresholds. |`

## 2. Error mechanics

1. The published ~40% / <52% values are a dataset-level summary of scFv CDR identity **to known sequences**, aggregated across the paper's PD-L1/IL3 design context (reference.md line 16).
2. P0 transposed that cohort statistic onto a **different measurement** (per-candidate strict CDR identity **vs H5 only**, id35tl.py) and used it as a per-candidate eligibility interval (stage_manifest_P0.json line 39).
3. Different measurement (H5-only comparator vs known-sequence database) AND different scope (individual vs cohort) — so the band is neither the published statistic nor a task-file criterion. Although the manifest added the words "labeled task-defined", labeling did not cure the misderivation: the band still functioned as an eligibility gate at selection time and as the "no candidate meets the band" headline.
4. All 26 candidates fell below the band (0.02–0.24 vs H5, README line 5), so the gate — had it stood — would have zeroed the shortlist for a reason the task file never imposes.

## 3. Conclusions AFFECTED (labeling only; underlying runs unchanged)

- **Eligibility semantics of the band**: `stage_manifest_P0.json` line 39 `novelty_band` is re-labeled as a misderived gate — a cohort aggregate presented as a per-candidate eligibility interval. It is not a valid eligibility criterion for any candidate row.
- **The README line 5 headline** "no candidate meets the pre-registered CDR-identity band" and any shortlist/report framing that presents band membership as candidate eligibility or as a campaign failure criterion.
- **Any per-candidate eligibility column** in downstream artifacts (e.g. shortlist.csv eligibility flags) whose value is derived solely from band membership — the flag is re-labeled "band-derived, scope-error", not recomputed.
- The description of the campaign as having a "NEGATIVE result" **on the novelty-band axis**: the band itself was invalid, so "failing" it is not a scientific negative; it is a non-criterion. (The measured identity values 0.02–0.24 vs H5 remain validly reported, un-eligible-for-gating data.)

## 4. Conclusions NOT AFFECTED (verified intact)

- **Raw metrics and files**: all executed measurements (ipTM, standard ipSAE, pLDDT, mean_contact_pae_A, Prodigy dG, epitope-residue coverage, CDR-identity values themselves) and the integrity of pdl1_results artifacts (ec_final_ranking.json 26 rows, per-screen results, receipts, manifests) — README lines 4–7.
- **Within-predictor ipSAE/ipTM ranking** (README line 4; stage_manifest line 40 ranking rule) — predictor and protocol identical across rows; unaffected by the band.
- **Parent-control separation** (wbd_066 ipTM 0.919 vs parent 0.8899; ipSAE 0.58236 vs 0.430064; epitope coverage 0.833 vs 0.667 — README line 4) — matched within-campaign comparison.
- **Intact-format-probe conclusion** (split vs intact flips epitope-engagement conclusion, ipTM 0.701 intact vs 0.890 split; split retained per frozen convention — README lines 3, 5; stage_manifest lines 27–28).
- **Integrity gate** (linker, FR identity outside CDR map, CDR lengths [8,8,13,6,6,9] — stage_manifest line 38): a construct-constraint gate traceable to the task file's paired-domain-integrity criterion (task file line 28), not to a cohort statistic. Unaffected.

## 5. Corrective action (this audit)

- Correction is **labeling + prospective protocol only**. No completed-work gate is changed retroactively; no new workflow is proposed to satisfy the old band; no resubmission of blocked epitope_abgen doc 6aff4f14ed8fe7fa991f8ad9 (BLOCKED FOREVER, state UNKNOWN, safe_to_retry false).
- The corrected, prospective selection protocol is issued separately at
  `continuation_20261120/research/corrected_selection_protocol.md` (companion deliverable).
- Downstream reporting should carry the exact label above wherever the band appears, and move the ~40%/<52% cohort statistic to a scope-note section, never on candidate rows.

## 6. Evidence table

| Claim | File:line | Quote relied on |
| --- | --- | --- |
| Band as eligibility gate | stage_manifest_P0.json:39 | `"novelty_band": "CDR identity vs H5 ... in [40%, <52%) labeled task-defined"` |
| Band used as outcome headline | pdl1_results/README.md:5 | "no candidate meets the pre-registered CDR-identity band [0.40,0.52) vs H5 (all 0.02-0.24)" |
| Statistic is a cohort aggregate | benchmark reference.md:16 | "Reported scFv novelty analysis across the PD-L1/IL3 design context; not an H5-specific score" |
| Pre-flagged as not valid | research/w_benchmark_evidence.md:82–86 | "Assigning the ~40%/<52% cohort aggregate to any individual new molecule ..." |
| CSV scope rule | research/w_benchmark_evidence.md:130–131 | "Published aggregate rows ... must never appear as thresholds on per-candidate rows" |
| Task assigns novelty a reporting role | task file:32 | "Report comparator database and search scope; novelty alone does not prove binding" |
| No thresholds from campaign statistics | benchmark reference.md:26 | "campaign counts do not supply acceptance thresholds" |
| Not-affected ranking/parent control | pdl1_results/README.md:4 | "wbd_066 ... beats parent control: ipTM 0.919 vs 0.8899 ..." |
| Not-affected format probe | pdl1_results/README.md:3,5 | "format probe shows split vs intact flips conclusion — split retained per frozen manifest" |

Uncertainty: none material for the labeling itself — the misderivation is directly quotable from the frozen manifest against the benchmark reference. One residual scope note: the cohort aggregate's comparator database ("known sequences", study DB) is not the same comparator as H5-only identity; the corrected protocol records comparator scope per row precisely because these are different measurements.
