# task_004 LCAT reference Fab CDR-H3 reconstruction — phase-3 evaluation report

Built (UTC): 2026-11-19T21:17:21Z. Bundle: `BASE/lcat_results/` (5 files). Run lineage: phase-3 metric rows
produced by prior analyst run sa-0-c22aeee7 (58/58 rows, stage=candidates_done); this run
(sa-0-cec4e63a) performed rollups and bundle authoring ONLY — no metric recomputation, no network
or scientific-service calls.

## Mask definition

From `runs/masked_input/masked_input_gate.json` (all checks pass): coordinates-removed mask — ALL
ATOM/HETATM rows for antibody heavy chain C residues with IMGT position 105–117 inclusive
(insertion codes 111A–C, 112A–C observed; 19 position tokens) deleted from the public 5BV7 complex
(heavy=C, light=B, antigen=A per rabd_test.json); every other byte unchanged (4845→4690 rows,
155 atom rows, 19 residues removed). Antigen chain A L4F/N5D preserved. Masked-input sha256
`cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1`; native source sha256 `bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783`.

## Reference exposure (training-overlap caveat)

The reference complex is the PUBLIC PDB entry 5BV7, and the reused AbFlow prior run conditions on
the authors' released RAbD test-split surface features for this entry (wf1). Recovery numbers in
this bundle are therefore reconstruction measurements under declared protocols, NOT blind-benchmark
evidence of generalization; 5BV7 is in the paper's 60-case test manifest. wf2/wf3 conditioned on the
same public native structure (in-context / fixed-scaffold), equally not blind.

## Comparison limits

- **Single case vs 60-case aggregates.** Every `our_single_case` row is one antibody–antigen case
  (5BV7); the published Table-1 values are means±SD over the 60-case RAbD test set. One case cannot
  establish or refute an aggregate mean; rows are labeled and never blended.
- **Lane protocol differences (declared deviations).**
  - wf1 (AbFlow prior-run reuse): sampler-level cmask regenerates ALL antibody framework COORDINATES
    (framework sequence checked 0-edit); H3-only smask; ranking frozen by pose-blind pmets before any
    native scoring.
  - wf2 (DiffAb): `backbone_retained` in-context conditioning on the full native complex (native H3
    backbone included as conditioning); outputs Chothia-renumbered and terminally cropped (H−1/L−3,
    recorded as alignment gaps, not edits). **Framework-retention check CORRECTED (review MAJOR #5):**
    the original token-number match across IMGT-vs-Chothia numbering was confounded (superseded max
    39.41 Å / mean 12.63 Å); the corrected ordinal-index match (file order, N-terminal aligned,
    chains B+C, out-of-designed-window only, cropped termini excluded via intersection) shows the
    framework is retained EXACTLY: max and mean CA deviation 0.0 Å over 212 compared CA atoms per
    candidate, 0 out-of-window resname mismatches, all 16 candidates.
  - wf3 (AntiBMPNN): fixed-scaffold sequence-only redesign on the wf2-0000-completed backbone
    (sequentially renumbered); no structural output, so RMSD/TM/lDDT/DockQ not computable.
- **RMSD discrepancy resolution status: UNRESOLVED.** The benchmark reference states the paper's
  RMSD descriptions differ between Section 5.2 and Appendix C and must be resolved before claiming
  exact reproduction; the paper itself is not available locally and no network calls were permitted
  in this run (note: `reference.md` WAS readable in this run — the refusal recorded in the dispatch
  context did not recur — so Table-1/Table-2 values were verified directly against it). All RMSDs in
  this bundle are under our own declared definitions (`metrics.json#definitions`): global no-refit
  (framework-superposed, in-place window) and local window Kabsch, backbone and CA variants. No
  paper-reproduction claim is made. Table-1-style and Table-2-style values are never merged.
- **TM-score scale (declared).** Stored TM values are raw TM-sums (the phase-3 implementation does
  not divide by L_norm at output): chain C ~119, B+C ~226. The tables also give the derived
  normalized value (raw / 126, raw / 235), explicitly labelled derived; only those sit on the 0-1
  scale of the published Table-1 aggregate.
- **Implementation substitutions (declared).** USalign/TMscore binary and pip dockq are not installed
  on this host; TM-score, lDDT and DockQ were computed with the declared reimplementations recorded
  in `metrics.json#definitions` and `environment_check.json`.
- **Clash flag artifact.** `clash_flag_pass_0_01` is false for every structural candidate because the
  phase-3 `clash_fraction` denominator only counted sub-threshold pairs (fraction 1.0 by
  construction) and the numerator includes bonded consecutive-residue atoms; it is a
  non-discriminating implementation artifact, excluded from eligibility, raw counts retained.

## Per-lane results

All values are reconstruction-accuracy measurements vs the public native 5BV7 under the declared
definitions. Higher is better for AAR/CAAR/TM/lDDT/DockQ; lower for RMSD (A = angstrom).

### wf1 AbFlow — H3-only, UNIQUE level (4 unique designed CDR-H3 sequences; representative = first member in frozen order) (n=4)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.5263 | 0.5263 | 0.5263 | 4/4 |
| CAAR | 0.2857 | 0.2857 | 0.2857 | 4/4 |
| TM-score chain C (raw sum) | 119.3263 | 119.3366 | 119.4373 | 4/4 |
| TM-score Fab B+C (raw sum) | 226.7618 | 226.7702 | 226.8189 | 4/4 |
| lDDT window | 0.5377 | 0.5341 | 0.5508 | 4/4 |
| lDDT Fab | 0.8228 | 0.8229 | 0.8233 | 4/4 |
| DockQ | not_computable | | | 0/4 |
| RMSD global no-refit (backbone, A) | 2.9430 | 2.9456 | 2.8981 | 4/4 |
| RMSD global no-refit (CA, A) | 2.6512 | 2.6449 | 2.6066 | 4/4 |
| RMSD local window (backbone, A) | 1.9927 | 1.9982 | 1.9389 | 4/4 |
| RMSD local window (CA, A) | 2.0004 | 1.9996 | 1.9606 | 4/4 |
| TM-score chain C (derived normalized) | 0.9470 | 0.9471 | 0.9479 | 4/4 |
| TM-score Fab B+C (derived normalized) | 0.9649 | 0.9650 | 0.9652 | 4/4 |

Representatives (frozen order): one_shot/5bv7_h3_000, then g30 pmets-rank order 5bv7_h3_011,
5bv7_h3_022, 5bv7_h3_016. Unique-level structural metrics are the representative member's values
(declared), not an average.

### wf1 AbFlow — H3-only, RAW level (one_shot 1 + abflow_g30 32, frozen order) (n=33)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.5263 | 0.5263 | 0.5263 | 33/33 |
| CAAR | 0.2857 | 0.2857 | 0.2857 | 33/33 |
| TM-score chain C (raw sum) | 119.3909 | 119.4033 | 119.6091 | 33/33 |
| TM-score Fab B+C (raw sum) | 226.8003 | 226.8094 | 226.9537 | 33/33 |
| lDDT window | 0.5370 | 0.5361 | 0.5508 | 33/33 |
| lDDT Fab | 0.8227 | 0.8227 | 0.8237 | 33/33 |
| DockQ | not_computable | | | 0/33 |
| RMSD global no-refit (backbone, A) | 2.9313 | 2.9262 | 2.8300 | 33/33 |
| RMSD global no-refit (CA, A) | 2.6321 | 2.6240 | 2.5263 | 33/33 |
| RMSD local window (backbone, A) | 1.9789 | 1.9711 | 1.9312 | 33/33 |
| RMSD local window (CA, A) | 1.9878 | 1.9793 | 1.9380 | 33/33 |
| TM-score chain C (derived normalized) | 0.9475 | 0.9476 | 0.9493 | 33/33 |
| TM-score Fab B+C (derived normalized) | 0.9651 | 0.9651 | 0.9658 | 33/33 |

### wf1 AbFlow — multi_cdr track (SEPARATE six-CDR track; never merged into H3-only) (n=1)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.4211 | 0.4211 | 0.4211 | 1/1 |
| CAAR | 0.1429 | 0.1429 | 0.1429 | 1/1 |
| TM-score chain C (raw sum) | 118.5964 | 118.5964 | 118.5964 | 1/1 |
| TM-score Fab B+C (raw sum) | 225.4200 | 225.4200 | 225.4200 | 1/1 |
| lDDT window | 0.4528 | 0.4528 | 0.4528 | 1/1 |
| lDDT Fab | 0.8167 | 0.8167 | 0.8167 | 1/1 |
| DockQ | not_computable | | | 0/1 |
| RMSD global no-refit (backbone, A) | 2.6675 | 2.6675 | 2.6675 | 1/1 |
| RMSD global no-refit (CA, A) | 2.6668 | 2.6668 | 2.6668 | 1/1 |
| RMSD local window (backbone, A) | 2.6244 | 2.6244 | 2.6244 | 1/1 |
| RMSD local window (CA, A) | 2.6302 | 2.6302 | 2.6302 | 1/1 |
| TM-score chain C (derived normalized) | 0.9412 | 0.9412 | 0.9412 | 1/1 |
| TM-score Fab B+C (derived normalized) | 0.9592 | 0.9592 | 0.9592 | 1/1 |

### wf2 DiffAb — H3-only in-context (16 candidates, freeze order) (n=16)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.2928 | 0.3158 | 0.3684 | 16/16 |
| CAAR | 0.1250 | 0.1429 | 0.4286 | 16/16 |
| TM-score chain C (raw sum) | 118.0518 | 118.1447 | 120.0581 | 16/16 |
| TM-score Fab B+C (raw sum) | 225.6196 | 225.7358 | 227.7011 | 16/16 |
| lDDT window | 0.6641 | 0.6587 | 0.7226 | 16/16 |
| lDDT Fab | 0.9761 | 0.9757 | 0.9800 | 16/16 |
| DockQ | 0.0002 | 0.0002 | 0.0002 | 16/16 |
| RMSD global no-refit (backbone, A) | 4.1001 | 4.1450 | 2.7307 | 16/16 |
| RMSD global no-refit (CA, A) | 4.1277 | 4.1507 | 2.7757 | 16/16 |
| RMSD local window (backbone, A) | 2.7165 | 2.6915 | 2.1404 | 16/16 |
| RMSD local window (CA, A) | 2.7936 | 2.8438 | 2.1963 | 16/16 |
| TM-score chain C (derived normalized) | 0.9369 | 0.9377 | 0.9528 | 16/16 |
| TM-score Fab B+C (derived normalized) | 0.9601 | 0.9606 | 0.9689 | 16/16 |

### wf2 DiffAb — H3-only, ELIGIBLE-ONLY (review MINOR #6; excludes ineligible H3_0011) (n=15)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.2947 | 0.3158 | 0.3684 | 15/15 |
| CAAR | 0.1238 | 0.1429 | 0.4286 | 15/15 |
| TM-score chain C (raw sum) | 117.9485 | 118.0410 | 120.0581 | 15/15 |
| TM-score Fab B+C (raw sum) | 225.5172 | 225.7131 | 227.7011 | 15/15 |
| lDDT window | 0.6637 | 0.6587 | 0.7226 | 15/15 |
| lDDT Fab | 0.9758 | 0.9754 | 0.9787 | 15/15 |
| DockQ | 0.0002 | 0.0002 | 0.0002 | 15/15 |
| RMSD global no-refit (backbone, A) | 4.1710 | 4.1511 | 2.7307 | 15/15 |
| RMSD global no-refit (CA, A) | 4.1899 | 4.1541 | 2.7757 | 15/15 |
| RMSD local window (backbone, A) | 2.7253 | 2.7855 | 2.1404 | 15/15 |
| RMSD local window (CA, A) | 2.7934 | 2.8911 | 2.1963 | 15/15 |
| TM-score chain C (derived normalized) | 0.9361 | 0.9368 | 0.9528 | 15/15 |
| TM-score Fab B+C (derived normalized) | 0.9596 | 0.9605 | 0.9689 | 15/15 |

Kept ALONGSIDE the all-16 table above (both labelled, never blended). H3_0011 is
ineligible on window CA–CA continuity (4.2169 Å > 4.2 Å).

### wf3 AntiBMPNN — sequence-only (8 candidates; structural metrics not computable) (n=8)

| metric | mean | median | best | n computable |
|---|---:|---:|---:|---:|
| AAR | 0.2566 | 0.2632 | 0.3158 | 8/8 |
| CAAR | 0.0536 | 0.0000 | 0.1429 | 8/8 |
| TM-score chain C (raw sum) | not_computable | | | 0/8 |
| TM-score Fab B+C (raw sum) | not_computable | | | 0/8 |
| lDDT window | not_computable | | | 0/8 |
| lDDT Fab | not_computable | | | 0/8 |
| DockQ | not_computable | | | 0/8 |
| RMSD global no-refit (backbone, A) | not_computable | | | 0/8 |
| RMSD global no-refit (CA, A) | not_computable | | | 0/8 |
| RMSD local window (backbone, A) | not_computable | | | 0/8 |
| RMSD local window (CA, A) | not_computable | | | 0/8 |
| TM-score chain C (derived normalized) | not_computable | | | 0/8 |
| TM-score Fab B+C (derived normalized) | not_computable | | | 0/8 |

wf1 DockQ: not computed (phase-3 driver returned null for the wf1 lane; only wf2 carries DockQ under
the declared reimplementation). wf3 AAR note: window mapped by heavy-seq indices 96–114 per freeze.

## Constraint compliance summary

Eligibility = pairing preserved + antigen L4F/N5D preserved + window CA–CA continuity ≤ 4.2 Å +
zero out-of-mask heavy sequence edits (clash flag excluded as declared artifact).

| lane | eligible | ineligible | notes |
|---|---:|---:|---|
| wf1 h3_only (33) | 33 | 0 | zero out-of-mask edits; framework coordinates regenerated (declared deviation) |
| wf1 multi_cdr (1) | 0 | 1 | h3-only mask definition not applicable: 1 heavy edit (IMGT 57) + 10 light edits are within six-CDR track scope; six-CDR containment not recomputed |
| wf2 (16) | 15 | 1 | terminal cropping recorded as alignment gaps, not edits |
| wf3 (8) | 8 | 0 | sequence-level compliance only; structural metrics not computable |

## Evidence pointers

- Candidate PDBs: `runs/wf1_abflow/candidates/{one_shot,abflow_g30,multi_cdr_1shot}/`,
  `runs/wf2_diffab/candidates/raw_run/config_h3only_wf2h3/.../H_CDR3/`, wf3 `.fa` files in
  `runs/wf3_antibmpnn/candidates/`.
- Freeze manifests: `runs/{wf1_abflow,wf2_diffab,wf3_antibmpnn}/candidates_freeze.json` (sha256 in
  `metrics.json#provenance`).
- Per-candidate rows: `runs/phase3_eval/metrics_rows/*.json` (58).
- Native records: `runs/phase3_eval/native_cdrh3_record.json`, `native_contact_set.json`.
- wf1 frozen pmets ranking: `/home/boltzmann10/lcat_task004/run_5bv7_abflow/gen_g30/shortlist_frozen.csv`
  (+ `gen_1shot/`), mirrored in `metrics.json#wf1_frozen_ranking`.
- Lane descopes: `runs/wf4_agcdr_diff/job_record.json`, `runs/wf5_igdesign/gate_check.md`,
  `runs/wf6_tooluniverse/registry_findings.md`.

## Phase-3 corrections (post-review, run sa-0-71400e90)

Independent review (reviewer run sa-0-7fa84234) found issues in the original bundle (built by
sa-0-cec4e63a). Corrections applied — nothing silent; superseded values preserved in-row:

- **MAJOR #5 — wf2 framework retention was numbering-confounded.** Original token-number match
  compared IMGT (conditioning) tokens to Chothia-renumbered (candidate) tokens, so equal tokens
  denoted different residues. Recomputed for all 16 candidates with ordinal index matching
  (file order, N-terminal aligned; chains B and C; out-of-designed-window positions only; the
  designed window occupies file ordinals 95–113 in both files; terminal cropping H−1/L−3 handled
  by comparing the N-terminal-aligned intersection). **Corrected result: framework retained
  exactly — max and mean CA deviation 0.0 Å (212 out-of-window CA atoms per candidate: 106
  chain C + 106 chain B), 0 out-of-window resname mismatches, all 16 candidates.** Superseded
  confounded values (max 39.41 Å / mean 12.63 Å) preserved per-candidate in
  `framework_retention_vs_conditioning.superseded_confounded_result`.
- **MINOR #3 — tm_note relabelled.** All 50 affected rows (34 wf1 + 16 wf2) now describe the
  stored value as the raw TM-sum, with derived normalized = raw/L_norm (L = 126 chain C,
  235 B+C), consistent with `definitions.tm_score.value_scale`. Stored values unchanged.
- **MINOR #6 — wf2 eligible-only rollup added (n=15).** Excludes ineligible H3_0011; kept
  alongside the labelled n=16 rollup in `metrics.json`, `benchmark_comparison.csv` (rows
  labelled 'wf2 eligible-only n=15') and the table above; never blended.
- **MINOR #7 — fasta completion provenance declared.** Light C-terminal completion residues
  'LGQ' (source: native light B terminus, `research/sources/dataset_5bv7.pdb` chain B) and the
  heavy N-terminal gap policy (H−1 retained, not filled) are now declared in the
  `designed_sequences.fasta` header block and `metrics.json` provenance.
- **MINOR #8 — recorded as gap, no fix.** Clash metric non-informative (denominator artifact);
  already disclosed in `definitions.clash_flag_caveat`; excluded from eligibility, raw counts
  retained.

Full correction record: `metrics.json#phase3_corrections`. shortlist.csv unchanged
(eligibility decisions unaffected by these corrections).

## Closing statement

All results in this bundle are computational CDR-H3 reconstruction-accuracy measurements against a
public reference structure. **Reconstruction accuracy does not establish improved LCAT binding or
agonist activity.** No binding, affinity, specificity, function or developability measurement was
made or is implied; no candidate is an experimentally validated monoclonal antibody.
