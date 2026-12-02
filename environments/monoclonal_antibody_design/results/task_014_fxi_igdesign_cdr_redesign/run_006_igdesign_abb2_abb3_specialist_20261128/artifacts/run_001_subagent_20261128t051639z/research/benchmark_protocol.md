# Prospective benchmark protocol — task_014_fxi_igdesign_cdr_redesign

Status: PROSPECTIVE. No MAIN results exist for this run at protocol authoring time. This
document defines controls, endpoints, match conditions, required output fields and
post-execution verification steps. It does not report new results.

Authoritative inputs (sha256 verified at authoring):
- task: d7055de943e5768baf73db705feffed843abf032936f57e7e13b5c252265e4b5
- benchmark reference.md: a38cb6f87b18fbc6ec7744834b5a50a90ad18398fc1cafc71257d4ce3b28965c
- ENVIRONMENT_SPEC.md: 13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47

## 1. Identity and frozen inputs to preserve
- Target: human factor XI, exact supplied reference construct; reference complex 6HHC,
  chains remapped A=VL, B=VH, C=FXI (as in prior prepared Fv).
- Parent: Osocimab. VH=120 aa, VL=107 aa in the prepared Fv.
- Native HCDR1=GFTFSQYG (8), HCDR2=IGPSGGST (8), HCDR3=TRGGPYYYYGMDV (13).
- Editable masks, IgDesign zero-based indices in the 120-aa VH: HCDR1 25-32, HCDR2 50-57,
  HCDR3 96-108. Joint HCDR123 = 29 positions (1-based 26-33, 51-58, 97-109).
- Scopes MUST stay separately labelled: HCDR3-only (13 positions) and HCDR123 (29 positions).
  Do not pool their denominators or maxima.
- VL and all protected VH framework residues are invariant across every arm.

## 2. Control arms (minimum set for a defensible comparison)
1. Unmodified reference (native Osocimab VH/VL sequence) — sequence-validity identity control
   and structural self-comparison anchor. Expected: zero edits, AAR=1.0 by definition,
   scRMSD=0.0 vs a predicted-native self-reference by construction (label as self, not a
   performance result).
2. Masked native reconstruction with the NATIVE editable sequence retained in the evaluator
   — the positive control for the reconstruction endpoint. Evaluator must keep the exact
   native CDR sequences as the answer key; missing native key => AAR unavailable, not zero.
   Execute 1-shot (n=1, fixed seed) and best-of-100 (n=100 pool, fixed seed) separately.
3. Candidate arm(s) — designed HCDR3-only and HCDR123 variants, with declared generation
   method, checkpoint revision, seed/grid, sampling count and candidate hashes.
4. Cross-method/arm comparison only when predictor, preparation and assembly match (see 4).

A failed positive control (e.g. evaluator cannot recover native when fed native, wrong chain
map, wrong mask) blocks all comparisons that depend on it. Report the failure; do not drop
the control or cherry-pick a favorable predictor.

## 3. Endpoints, definitions and match conditions
E1 Sequence validity (computed):
- Definition: every heavy-chain substitution lies inside the declared mask; protected VH
  positions and the full VL chain are identical to reference; VH/VL pairing preserved;
  CDR lengths within declared allowed lengths. Direction: pass/fail. Unit: fraction of
  valid candidates + per-candidate edit list. Reject out-of-mask edits from shortlist.
- Match: same numbering map and reference pair for all arms.

E2 Amino-acid recovery / AAR (computed), masked reconstruction only:
- Definition: fraction of position-aligned designed residues matching the native sequence at
  the evaluated positions. Unit: fraction 0-1, higher better. Per-CDR AAR + joint
  length-weighted AAR over one candidate's designed positions.
- Reporting separation (hard rule): report 1-shot (n=1) and best-of-100 (best over a distinct
  n=100 pool with its stated sampling grid/seed) as SEPARATE rows. Never write a best-of-100
  maximum into a 1-shot field. State the sampling rule, n, seed/grid, and native answer key.
  Per-CDR maxima may come from different sequences; joint recovery MUST come from one sequence.
- Denominator: HCDR3-only = 13 positions; HCDR123 = 29 positions. Protected framework/VL
  excluded. No cross-scope denominators.
- If the native key, evaluated positions or sample count are absent in the evaluator record,
  AAR is unavailable — do not substitute the published aggregate.

E3 Structural consistency / scRMSD (computed), predictor-specific:
- Regions reported SEPARATELY: HCDR1, HCDR2, HCDR3, HCDR123 (joint), and whole Fv. Do not
  collapse HCDR123 into HCDR3 or average regions into a composite.
- Unit: angstrom, lower better. Match conditions for ANY numeric comparison:
  identical predictor + model revision, identical reference structure and how it was generated,
  identical atom selection (e.g. C-alpha only), identical correspondence/sequence-echo
  verification, identical alignment/fit set (e.g. single Kabsch on VH non-CDR + all VL, no
  refit), identical measured-atom regions, identical construct/chain roles, and stated
  self-check (native vs itself = 0.0).
- A value computed against a PREDICTED native Fv is candidate-to-model agreement, NOT accuracy
  against the 6HHC crystal coordinates. DockQ/true docking accuracy requires model+native
  complexes with valid chain/residue maps; absent those it is unavailable, not zero.
- No universal predicted KD or 0-100 composite is required or defensible here.

E4 Candidate selection / shortlist (computed ranking, interpretation of evidence):
- Rank only distinct eligible pairs (unique CDR tuple / sequence hash) that pass E1.
- Record changes from reference (per-CDR substitutions), n_substitutions, AAR, all five scRMSD
  regions, sequence hash, and an explicit exclusion reason for every non-selected candidate.
- Preserve framework and VL constraints; deduplicate by hash before ranking; do not let a
  best-of-N maximum and a specific evaluated candidate be conflated without a source link.

## 4. Defensible vs indefensible comparisons
DEFENSIBLE (matched):
- 1-shot vs best-of-100 AAR within one method/scope with stated n and seed — both are executed,
  same native key, but report as separate sampling budgets (best-of-100 is an upper envelope,
  not a like-for-like per-sample score).
- Ranked candidate scRMSD differences within one evaluator run where predictor, reference
  geometry, atoms, alignment and regions are identical (e.g. all candidates vs the same
  Boltz2-predicted native Fv, C-alpha, single framework fit).
- Sequence-validity pass counts and exclusion accounting across arms using the same mask map.

NOT DEFENSIBLE (do not claim):
- New Boltz2 single-model candidate scRMSD vs released ABB2/ABB3/ABB3-LM/ESMFold positive-
  control numbers in reference.md. Predictor, ensemble/single-model status, reference and
  fitting protocol differ. Magnitudes may be shown as source-reported CONTEXT ONLY, explicitly
  labelled non-comparable; they do not establish that new candidates beat the benchmark.
- Per-case comparison of executed AAR to any preprint AGGREGATE — the aggregate is not a
  candidate measurement or a universal threshold.
- Treating confidence/contact/sequence-likelihood or predicted developability as experimental
  affinity/function/immunogenicity. No candidate affinity was measured; none is implied.
- Inheriting a threshold or cap across predictors, or relaxing a frozen alignment/mask/selection
  rule to make a candidate qualify.

## 5. Required fields in MAIN outputs
metrics.json (computed/executed values):
- identity: task_id, run_id, generated_utc, method + checkpoint revision, predictor/version.
- native: full VH and VL sequences, per-CDR native sequences (answer key), chain map,
  evaluated_positions_zero_based per CDR, mask definition, allowed loop lengths.
- aar: per scope and per sampling rule {scope, n_samples, seed/grid, one_shot{per_cdr_aar,
  overall_aar, sample_index, sequences}, best_of_n{same + sample_index}, mean_aar, best_rule}.
  Explicit separate keys for hcdr3_1shot, hcdr3_best100, hcdr123_1shot, hcdr123_best100.
- scrmsd: protocol{predictor+version, reference structure + how generated, atoms, units,
  alignment/fit set, correspondence check, regions_0based_vh}, self_check (all 0.0),
  candidates{id: {hcdr1,hcdr2,hcdr3,hcdr123,fv}}. Keep HCDR3 and HCDR123 separate.
- candidate_counts: samples_generated, unique_cdr_tuples per scope, evaluated_structurally,
  shortlist size. Provenance: reference complex, benchmark_csv_sha256, checkpoint names,
  predictor doc/job IDs, sequence_echo verification, candidate hashes.
- value_class per endpoint: computed | measured_experimental | source_reported | unavailable
  | not_applicable. Missing values are null/absent, never 0.
- caveats: recovery/scRMSD != affinity; predictor-specific non-comparability; any fp16/precision
  or single-model deviations from source protocol.

benchmark_comparison.csv (one row per endpoint x value class x scope):
- columns: endpoint, scope, value_class(executed_computed|source_reported|...), sampling_rule,
  n_samples, seed, candidate_id or "aggregate", this_run_value, unit,
  published_reference_value, published_reference_predictor, published_scope,
  comparator_label(matched|conditionally_comparable|non_comparable|unavailable|not_applicable),
  comparator_note.
- Hard rule: published reference values must occupy rows labelled source_reported with a
  non_comparable/context-only comparator label when the predictor/protocol differs; executed
  values occupy separate computed rows. Never place a published number in this_run_value.
- Missing published per-case AAR -> "not published per-case in reference.md", not 0.

shortlist.csv: rank, candidate_id, scope, changes_from_reference, n_substitutions, AAR,
five scRMSD columns, sequence_hash, entry_role(candidate|reference_control|native_control),
source_candidate_id, and exclusion_reason for excluded rows.

## 6. Post-execution verification checklist (for MAIN; I do not execute)
- Re-hash task/benchmark inputs and confirm unchanged from section 0.
- Confirm identity: task_id/run_id, VH/VL sequences, pairing, chain roles (A=VL,B=VH,C=FXI),
  native CDR answer key, mask indices, numbering, units.
- Confirm positive-control native recovery and scRMSD self-check = 0.0; a failed control blocks
  dependent comparisons.
- Confirm 1-shot and best-of-100 are distinct rows with correct n/seed; recompute AAR from
  evaluated positions for at least one candidate as a spot check (simple ratio, no special tool).
- Confirm scRMSD region separation and full match of predictor/reference/atoms/alignment across
  compared candidates; confirm native self = 0.0.
- Dedup shortlist by hash; verify every excluded candidate has a reason; verify no out-of-mask
  edits and no VL/framework changes.
- Reconcile source-reported published values as context only; confirm no claim of experimental
  affinity/function or of beating the released predictor-specific benchmark.
- Distinguish executed_computed / measured_experimental / source_reported / unavailable /
  not_applicable in every reported table.

## 7. Prior evidence — REUSE ASSESSMENT ONLY (not newly computed here)
Prior runs under science-environments/.../{src,results}/task_014...:
- run_001_antibmpnn_fixed_backbone: 20 HCDR3 + 20 HCDR123 samples; 10 Boltz2-evaluated.
- run_002_igdesign_native_reconstruction: 1+100 samples/scope; AAR HCDR3
  0.6923/0.8462, HCDR123 0.7241/0.7931; 10 Boltz2-evaluated.
- comparison.md: best evaluated whole-Fv deviation 0.3978 A (AntiBMPNN
  t014r001_hcdr123_scope_s05, AAR 0.6897); lowest HCDR3 1.3144 A
  (t014r002_hcdr3_best100_012, AAR 0.8462).
These are source-reported prior values from a different run tree. They inform protocol design
only and are NOT results of run_001_subagent_20261128T051639Z. Do not merge their numbers into
this run's executed values.

## 8. Limitation
No MAIN outputs existed at authoring. All measurements in sections 3-6 are requirements, not
observed results. Nothing here fabricates a score, structure, affinity or artifact hash.
