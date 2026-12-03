# Phase-3 evaluation report — task_004 LCAT reference Fab CDR-H3 reconstruction

Correction run: sa-0-71400e90 (this run). Bundle: `BASE/lcat_results/` (5 files, post-correction
sha256s at bottom). All work in phase 3 was pure local file work: zero network calls, zero
scientific-service submissions. Facts only.

## 1. Lane-by-lane status

| lane | status | detail |
|---|---|---|
| wf1 AbFlow (reuse) — H3-only | executed (prior run) + evaluated | one_shot 1 + abflow_g30 32 candidates reused from the authors'-tool prior local run (frozen pmets ranking, pose-blind, pre-native-scoring); 33/33 evaluated in phase 3; 4 unique designed CDR-H3 sequences at unique level |
| wf1 AbFlow (reuse) — multi_cdr track | executed (prior run) + evaluated | separate six-CDR track (multi_cdr_1shot, n=1); never merged into H3-only populations |
| wf2 DiffAb | executed + evaluated | H3-only in-context (`backbone_retained` conditioning on full native complex); 16/16 evaluated |
| wf3 AntiBMPNN | executed + evaluated | fixed-scaffold sequence-only redesign (wf2-0000-completed backbone, sequentially renumbered); 8/8 evaluated; structural metrics not computable (sequences-only lane, no completion adapter applied) |
| wf4 agcdr_diff | not_executed_runtime_contract_blocker | Boltzmann submit refused by the saved-specialist execution gate: the structured `delegate_task.assignment` carries `max_submissions={}` and `tool_arguments={}` — no frozen `tool_arguments.boltzmann_submit` for agcdr_diff. Descope record: `runs/wf4_agcdr_diff/job_record.json` `final_disposition` (status blocked_runtime_contract_freeze, decision authority MAIN, final descope decided in phase 3; doc written by child run sa-0-b9ac9b92). On-disk-evidenced connector refusals: 2 (sa-1-1aeba64c blocker.md upload-refusal; sa-0-3ad1cb76 job_record attempt-1 submit refusal, both `submitted=false, uploaded=false`, zero charges). MAIN asserted 6 refusals; only 2 are evidenced on disk — the additional 4 asserted refusals have no on-disk artifacts and are not verifiable from this tree. 0 submissions, 0 uploads, 0 charges. |
| wf5 IgDesign | descoped_conditioning_incompatible | gate NOT_CONFIRMED with file+line citations (`runs/wf5_igdesign/gate_check.md`): contract requires complete per-residue coordinates; coordinates-removed CDR-H3-masked conditioning incompatible |
| wf6 ToolUniverse | feasibility_only | registry/keyless lookups feasible; no antibody-generation capability and no credentials for gated endpoints (`runs/wf6_tooluniverse/registry_findings.md`) |

## 2. Per-lane metric summaries (post-correction)

All values are CDR-H3 reconstruction-accuracy measurements vs the public native 5BV7 under the
declared definitions in `metrics.json#definitions`. Higher is better for AAR/CAAR/TM/lDDT/DockQ;
lower for RMSD (A). TM values are raw TM-sums (derived normalized = raw/126 chain C, raw/235 B+C).

### wf1 AbFlow H3-only — UNIQUE level (n=4; representative = first frozen-order member)

| metric | mean | median | best |
|---|---:|---:|---:|
| AAR | 0.5263 | 0.5263 | 0.5263 |
| CAAR | 0.2857 | 0.2857 | 0.2857 |
| TM chain C (raw / derived norm) | 119.3263 / 0.9470 | 119.3366 / 0.9471 | 119.4373 / 0.9479 |
| TM Fab B+C (raw / derived norm) | 226.7618 / 0.9649 | 226.7702 / 0.9650 | 226.8189 / 0.9652 |
| lDDT window / Fab | 0.5377 / 0.8228 | 0.5341 / 0.8229 | 0.5508 / 0.8233 |
| DockQ | not computed (driver returned null for wf1) | | |
| RMSD global no-refit bb / CA | 2.9430 / 2.6512 | 2.9456 / 2.6449 | 2.8981 / 2.6066 |
| RMSD local window bb / CA | 1.9927 / 2.0004 | 1.9982 / 1.9996 | 1.9389 / 1.9606 |

### wf1 AbFlow H3-only — RAW level (n=33)

| metric | mean | median | best |
|---|---:|---:|---:|
| AAR | 0.5263 | 0.5263 | 0.5263 |
| CAAR | 0.2857 | 0.2857 | 0.2857 |
| TM chain C (raw / derived norm) | 119.3909 / 0.9475 | 119.4033 / 0.9476 | 119.6091 / 0.9493 |
| TM Fab B+C (raw / derived norm) | 226.8003 / 0.9651 | 226.8094 / 0.9651 | 226.9537 / 0.9658 |
| lDDT window / Fab | 0.5370 / 0.8227 | 0.5361 / 0.8227 | 0.5508 / 0.8237 |
| DockQ | not computed | | |
| RMSD global no-refit bb / CA | 2.9313 / 2.6321 | 2.9262 / 2.6240 | 2.8300 / 2.5263 |
| RMSD local window bb / CA | 1.9789 / 1.9878 | 1.9711 / 1.9793 | 1.9312 / 1.9380 |

### wf1 multi_cdr track — SEPARATE six-CDR track (n=1; never merged with H3-only)

| metric | value |
|---|---:|
| AAR | 0.4211 |
| CAAR | 0.1429 |
| TM chain C (raw / derived norm) | 118.5964 / 0.9412 |
| TM Fab B+C (raw / derived norm) | 225.4200 / 0.9592 |
| lDDT window / Fab | 0.4528 / 0.8167 |
| DockQ | not computed |
| RMSD global no-refit bb / CA | 2.6675 / 2.6668 |
| RMSD local window bb / CA | 2.6244 / 2.6302 |

### wf2 DiffAb H3-only — ALL candidates (n=16) and ELIGIBLE-ONLY (n=15, excludes ineligible H3_0011)

| metric | n=16 mean | n=16 median | n=16 best | n=15 mean | n=15 median | n=15 best |
|---|---:|---:|---:|---:|---:|---:|
| AAR | 0.2928 | 0.3158 | 0.3684 | 0.2947 | 0.3158 | 0.3684 |
| CAAR | 0.1250 | 0.1429 | 0.4286 | 0.1238 | 0.1429 | 0.4286 |
| TM chain C (raw / derived norm) | 118.0518 / 0.9369 | 118.1447 / 0.9377 | 120.0581 / 0.9528 | 117.9485 / 0.9361 | 118.0410 / 0.9368 | 120.0581 / 0.9528 |
| TM Fab B+C (raw / derived norm) | 225.6196 / 0.9601 | 225.7358 / 0.9606 | 227.7011 / 0.9689 | 225.5172 / 0.9596 | 225.7131 / 0.9605 | 227.7011 / 0.9689 |
| lDDT window / Fab | 0.6641 / 0.9761 | 0.6587 / 0.9757 | 0.7226 / 0.9800 | 0.6637 / 0.9758 | 0.6587 / 0.9754 | 0.7226 / 0.9787 |
| DockQ | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 | 0.0002 |
| RMSD global no-refit bb | 4.1001 | 4.1450 | 2.7307 | 4.1710 | 4.1511 | 2.7307 |
| RMSD global no-refit CA | 4.1277 | 4.1507 | 2.7757 | 4.1899 | 4.1541 | 2.7757 |
| RMSD local window bb | 2.7165 | 2.6915 | 2.1404 | 2.7253 | 2.7855 | 2.1404 |
| RMSD local window CA | 2.7936 | 2.8438 | 2.1963 | 2.7934 | 2.8911 | 2.1963 |

**wf2 framework retention vs conditioning — CORRECTED (review MAJOR #5).** Original values
(max 39.41 Å / mean 12.63 Å) were numbering-confounded (token-number match across IMGT
conditioning vs Chothia-renumbered candidate). Corrected ordinal-index match (file order,
N-terminal aligned, chains B and C, out-of-designed-window positions only — designed window
occupies file ordinals 95–113 in both files; terminal cropping H−1/L−3 handled via the
N-terminal-aligned intersection, cropped residues excluded rather than mismatched):
**max = 0.0 Å and mean = 0.0 Å for all 16 candidates**, 212 out-of-window CA atoms compared per
candidate (106 chain C + 106 chain B), 0 out-of-window resname mismatches. Framework retained
exactly; superseded confounded values preserved per-candidate in
`framework_retention_vs_conditioning.superseded_confounded_result`.

### wf3 AntiBMPNN — sequence-only (n=8)

| metric | mean | median | best |
|---|---:|---:|---:|
| AAR | 0.2566 | 0.2632 | 0.3158 |
| CAAR | 0.0536 | 0.0000 | 0.1429 |
| structural metrics (TM/lDDT/RMSD/DockQ) | not_computable — sequences-only lane; no completion adapter applied | | |

## 3. Constraint compliance outcome counts

Eligibility = pairing preserved + antigen L4F/N5D preserved + window CA–CA continuity ≤ 4.2 Å +
zero out-of-mask heavy sequence edits (clash flag excluded as declared artifact).

| lane | eligible | ineligible |
|---|---:|---:|
| wf1 h3_only (33) | 33 | 0 |
| wf1 multi_cdr (1) | 0 | 1 (h3-only mask not applicable; six-CDR containment not recomputed) |
| wf2 (16) | 15 | 1 (H3_0011: window CA–CA 4.2169 Å > 4.2 Å) |
| wf3 (8) | 8 | 0 (sequence-level compliance only) |

## 4. Reviewer findings and correction dispositions

Independent review by run sa-0-7fa84234 returned 10 findings. The dispatch to this correction
run itemized five; the remaining five findings' full text/severities were not passed through to
this specialist and live with the reviewer run's output — recorded here as not-itemized-in-dispatch
rather than reconstructed.

| finding | severity | disposition |
|---|---|---|
| #3 tm_note said 'normalized by native reference length' while stored values are raw sums | MINOR | FIXED — tm_note rewritten in all 50 affected rows (34 wf1 + 16 wf2) to describe the stored raw TM-sum with derived normalized = raw/L_norm (L = 126 / 235); definitions.tm_score.value_scale aligned; stored values unchanged |
| #5 wf2 framework_retention_vs_conditioning numbering-confounded (token match across IMGT vs Chothia) | MAJOR | FIXED — recomputed all 16 candidates with ordinal-index matching; 0.0 Å max/mean, 0 resname mismatches; superseded values preserved in-row |
| #6 wf2 rollups (n=16) included ineligible H3_0011 unflagged | MINOR | FIXED — eligible-only rollup (n=15) added alongside labelled n=16 in metrics.json rollups, benchmark_comparison.csv ('wf2 eligible-only n=15' rows), report.md; both kept, never blended |
| #7 fasta light 'LGQ' terminal completion undeclared; heavy H-1 gap | MINOR | FIXED — completion-provenance block added to designed_sequences.fasta header (source = native light B terminus) and metrics.json provenance.fasta_sequence_completion |
| #8 clash metric non-informative (denominator artifact) | MINOR | RECORDED AS GAP — no fix; disclosed in definitions.clash_flag_caveat; excluded from eligibility; raw counts retained |
| other five findings (#1, #2, #4, #9, #10 by elimination) | not itemized in this specialist's dispatch | not addressable here; not recorded as fixed |

Full correction record: `metrics.json#phase3_corrections` (per-candidate corrected retention
values, superseded values, verification results). shortlist.csv unchanged (sha256 identical:
eligibility decisions unaffected). State bumped to `bundle_corrected` with new bundle sha256s.

## 5. Phase-3 child run IDs

| run ID | role |
|---|---|
| sa-0-c22aeee7 | metric rows (58/58 rows verified on disk; child summary truncated at final summary — row set reconciled against state.json completed list and disk) |
| sa-0-cec4e63a | rollups + bundle authoring (original bundle) |
| sa-0-b9ac9b92 | wf4 descope doc (final_disposition appended to job_record.json) |
| sa-0-7fa84234 | independent reviewer (10 findings) |
| sa-0-71400e90 | this correction run (4 fixes applied, bundle re-verified) |
| sa-0-ae438734 | coordinator run |

## 6. Remaining gaps

- Clash metric denominator artifact — non-informative (MINOR #8, recorded, no fix); raw counts retained.
- wf1 DockQ null (phase-3 driver returned null for the wf1 lane); only wf2 carries DockQ under the declared reimplementation.
- RMSD paper-definition discrepancy UNRESOLVED (benchmark reference states the paper's RMSD descriptions differ between Section 5.2 and Appendix C; paper not available locally, no network permitted). Own declared definitions used; no reproduction claim. Table-1-style and Table-2-style values never merged.
- TM-score raw-sum scale: stored values are raw TM-sums; derived normalized values labelled derived (chain C /126, B+C /235).
- wf1 multi_cdr six-CDR containment not recomputed in phase-3 rows (track kept separate, ineligible under h3-only mask rules).
- reference.md provenance note: coordinator-level read refused once (recorded in dispatch context); child-level read succeeded and aggregate Table-1/Table-2 values were verified against it directly in this tree's bundle lineage.
- Training-overlap caveat: reference complex is the PUBLIC 5BV7 entry; wf1 conditions on the authors' released RAbD test-split surface features for this entry, wf2/wf3 condition on the same public native structure — reconstruction measurements, not blind-benchmark generalization evidence.
- Reconstruction accuracy does not establish improved LCAT binding or agonist activity; no binding, affinity, specificity, function or developability measurement was made; no candidate is an experimentally validated monoclonal antibody.
- wf4 refusal-count discrepancy: 2 on-disk-evidenced refusals vs MAIN-asserted 6 (4 asserted refusals lack on-disk artifacts).
- Reviewer findings not itemized in this dispatch (5 of 10) — unaddressed here by scope, not dismissed.

## Post-correction bundle sha256 (BASE/lcat_results/)

- designed_sequences.fasta `ca0495071eff1480e1912a9a980c3ff6ea1d232d1049789ac0e316b45ad6cf31`
- metrics.json `b1776f886c7843bd9e723ebaee89c6c6fef5880947ecd5770f17a42bef61ebaf`
- shortlist.csv `85fe85ac8bf4caaea991af0c67a6cb20e21d687f25ae810389f308323b5c3112` (unchanged)
- benchmark_comparison.csv `40315cab096158e126e8e373ea62674debf19c138a2fbabe0238099095e2c176`
- report.md `c1c4f77fa59d1870f39c93826c7cc3f5c0fa550aade24a8801c6cd5e9aa90cbe`

Verification performed post-correction: JSON reparse (metrics.json + all 58 metric rows), CSV
reparse (225 benchmark rows, 58 shortlist rows), FASTA record count (116), spot-check of 2
corrected wf2 rows (H3_0000, H3_0011: corrected retention 0.0/0.0 Å, superseded >30 Å, new
tm_note present).
