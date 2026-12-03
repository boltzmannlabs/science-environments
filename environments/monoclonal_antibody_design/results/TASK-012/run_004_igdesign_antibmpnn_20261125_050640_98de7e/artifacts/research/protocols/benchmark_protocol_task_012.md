# Benchmark protocol — task_012_acvr2b_igdesign_cdr_redesign
Phase: research (DEFINITION only). Author: monoclonal-benchmark-analyst. No computation performed here; MAIN executes.
Sources: research/RESEARCH_ASSIGNMENT.md (task root); benchmark/monoclonal_antibody_design/task_012_acvr2b_igdesign_cdr_redesign/reference.md; tasks/monoclonal_antibody_design/task_012_acvr2b_igdesign_cdr_redesign.md; inputs/Bimagrumab-ACVR2B.csv (sha256 5775fdfa2b23802aa4a295e7b98d3bbd52f4bd83440e33a3c9a0fca723dfcae9); inputs/5ngv.pdb; executed sibling conventions task_011 raw CSVs and task_015 run_005 run.json.

## 0. Canonical masks and reference sequences
- Chain map (verified from 5NGV ATOM records): H = VH 113 aa (resnum 2–114), L = VL-kappa 111 aa (resnum 2–112), A = ACVR2B ECD 93 aa (resnum 25–117). VH resnum = 0-based sequence index + 2.
- Editable masks (0-based VH sequence indexing, from released CSV, verified in-chain):
  - HCDR1 = positions 24–31 inclusive (8 aa); native GYTFTSSY (resnum 26–33)
  - HCDR2 = positions 49–56 inclusive (8 aa); native INPVSGST (resnum 51–58)
  - HCDR3 = positions 95–102 inclusive (8 aa); native ARGGWFDY (resnum 97–104)
  - HCDR123 = union of the three masks (24 positions)
  - Framework (protected) = every VH/VL position outside the declared mask; VL = fully protected in all conditions.
- Every evaluator must re-verify mask placement on its own numbering frame (0-based index, 5NGV resnum, predictor-local numbering) before scoring; a mask that cannot be mapped makes the affected endpoint unavailable, not zero.

## 1. Endpoint table (completion contract for MAIN)
| endpoint_id | meaning | definition / units / direction | construct & format | control/reference | required data | calculator & version | sampling & aggregation | uncertainty | match conditions | missing-evidence consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EP-AAR-H1/H2/H3 | per-CDR native amino-acid recovery (masked reconstruction) | matches/native-CDR-length over the CDR mask; dimensionless 0–1; higher better | VH sequence (FASTA/CSV), mask per §0 | native Bimagrumab CDRs (CSV-verified) | designed + native VH, mask, sample id, seed | deterministic sequence-diff evaluator (EP-TOOL-SEQ) | per-sample; see EP-AAR-1SHOT / EP-AAR-BO100 | sampling variance across the 100-sample set (report empirical sd of per-sample AAR) | identical mask, native length denominator, same generator/scope/seed policy | endpoint unavailable; never 0 |
| EP-AAR-AGG | pooled recovery over union mask | matches/24; 0–1; higher better | as above | as above | as above | as above | pooled-position over HCDR123 mask | as above | equal CDR lengths here make pooled == macro-average; state formula used | as above |
| EP-AAR-1SHOT | one-sample AAR per CDR + aggregate | value from exactly 1 sample: sample index 0 of the fixed-seed stream; seed recorded | 8 generator/scope cells (§4) | as above | n=1 per cell | as above | single sample, no aggregation | single-draw variance; do not treat as generator mean | same nesting convention across generators | endpoint incomplete unless the 1-shot sample exists |
| EP-AAR-BO100-ORACLE | best-of-100 AAR, oracle rule (benchmark-matched) | max per-CDR/aggregate AAR over the SAME n=100 seeded samples; 0–1; higher better | n=100 per cell | released benchmark definition ("maximum recovery over 100 generated samples") | all 100 samples with ids+seeds | as above | max over samples | oracle upper bound, not a deployable selection; selection uses the evaluation metric itself — labelled oracle | comparable to released best-of-100 framing only because the source used the same oracle rule | if n<100 usable samples, endpoint marked incomplete (not max over fewer) |
| EP-AAR-BO100-SCORE | best-of-100 AAR, model-score rule (deployable) | AAR of the sample selected by the generator's own score: IgDesign = argmin sum of ce_loss_independent_hcdrN over designed CDRs; AntiBMPNN = extremum of tool-reported score with its documented direction (pre-declared before unblinding) | n=100 per cell | none (metric-agnostic selection) | 100 samples + per-sample generator score | as above | select-then-read; report selected sample id | selection quality depends on score calibration | NOT numerically comparable to released best-of-100 values; report as separate column | if scores missing, endpoint unavailable |
| EP-SCRMSD-BOLTZ2-{H1,H2,H3,H123,FV} | self-consistency structural agreement of executed Boltz2 | backbone (N, Ca, C, O) RMSD in Å over scoped region after Kabsch superposition of framework residues (VH+VL outside HCDR123 union) onto crystal 5NGV chains H+L; lower better | Fv-only input (VH+VL sequence, NO antigen, no template), fixed seeds | crystal 5NGV H/L; native-control run of unmodified Bimagrumab Fv through the identical evaluator | model PDB, masks, atom set, seeds | Boltz2 via Boltzmann plugin + scRMSD calculator (EP-TOOL-RMSD) | 3 seeds for native control and each evaluated candidate; report per-seed and mean±sd | generative sampling noise (absent in deterministic released predictors); seed variance must be reported | §3 match conditions | failed prediction/identity → unavailable |
| EP-SCRMSD-REL-{ABB2,ABB3,ABB3-LM,ESMFold}-{region} | released predictor scRMSD (positive control) | source-reported values in Å from the hashed CSV positive-control row; lower better | n/a (not executed here) | released CSV row | none | n/a | none (single released value per cell) | transcription verified vs benchmark reference.md; predictor settings not re-derivable | ONLY comparable to a new value if the identical predictor is executed with identical settings; otherwise context-only | stays source_reported |
| EP-INTEGRITY-VL | VL fully preserved | byte-exact equality of emitted VL vs input VL; binary pass/fail | all emitted samples | input VL | emitted VL sequences | deterministic checker (EP-TOOL-CHK) | all samples | none (deterministic) | exact string compare | any fail → sample rejected + counted; >0 fails reported |
| EP-INTEGRITY-FW | framework protected | byte-exact equality outside declared mask (both chains) | all emitted samples | native VH framework | emitted VH + mask | as above | all samples | none | mask per §0 | any fail → sample rejected |
| EP-LEN | CDR length conformance | designed CDR length ∈ declared allowed set (native 8/8/8 under fixed backbone) | all emitted samples | native lengths | emitted CDRs | as above | all samples | none | fixed-backbone conditioning | length-variant sample: excluded from benchmark-matched AAR; counted + reported as extended-scope |
| EP-DIV (optional) | candidate sequence diversity | distinct CDR-sequence count / n; optional descriptor for shortlist | redesign sets | none | unique CDR tuples | EP-TOOL-SEQ | per cell | none | none | optional |

Measurement classes (kept separate everywhere): computed (new run), source_reported (released CSV / benchmark reference), unavailable, not_applicable. Missing values are never zeros.

## 2. AAR mechanics
- Positional alignment: fixed-backbone conditioning preserves numbering, so per-position comparison is index-wise within the mask; no gaps/insertions.
- Length-variable designs (if a generator emits them despite fixed backbone): left-align within the CDR window, matches over min(length) positions, denominator stays NATIVE length (8), overhang positions score 0; sample flagged length_mismatch and EXCLUDED from benchmark-matched comparison (released protocol is fixed-length), reported separately as extended-scope.
- HCDR3-only scope: H1/H2 AAR are trivially 1.0 (unmasked, copied) — report but mark not-informative; the informative cell is HCDR3 AAR.
- Reconstruction AAR (quality metric) vs redesign native-recovery fraction (divergence descriptor): identical formula, DIFFERENT interpretation; never mixed in one table without the scope label. In redesign, low recovery is not failure.

## 3. scRMSD comparability rules
Two scRMSD values are comparable only if ALL of: (1) identical predictor + version/settings (+ seed policy for generative ones); (2) identical input construct — Fv-only from sequence, same preparation; (3) identical reference — raw crystal 5NGV chains H+L, no refinement/minimization; (4) identical region mask (§0); (5) identical superposition scope — framework residues outside HCDR123 union; (6) identical atom selection — backbone N/Ca/C/O.
NOT valid: (a) any cross-predictor numeric comparison (e.g., executed Boltz2 design value vs released ABB2 value) — conflates predictor error with design consistency; such rows are context-only and must be labelled cross-predictor-context; (b) antigen-aware/complex-mode Boltz2 vs Fv-only released values — different endpoint (complex consistency), not comparable; (c) all-atom vs backbone; (d) different superposition scopes; (e) executed values vs released values of predictors not re-executed with identical settings.
Valid: within-Boltz2 deltas (design vs executed native control, same seeds policy); Boltz2 native-control magnitude as qualitative context vs released predictor magnitudes (labelled).
Pre-declared sanity heuristic (not a published threshold): executed Boltz2 native-control Fv scRMSD > 2× the released ESMFold Fv magnitude (2 × 1.1243 ≈ 2.25 Å) blocks comparisons pending investigation. Failed identity check blocks regardless of value.
Released values are dataset/positive-control scope: never assigned to new molecules, never thresholds.

## 4. Conditions matrix, controls, replicates
AAR cells (8): {scope: HCDR3-only | HCDR123} × {generator: IgDesign-local-holdout | AntiBMPNN-Boltzmann-remote} × {sampling: 1-shot | best-of-100(n=100)}.
Controls:
- C1 masked native reconstruction per generator×scope (1-shot + BO100) — sanity control and AAR quality context.
- C2 EP-INTEGRITY-VL on every sample (reject on fail).
- C3 EP-INTEGRITY-FW on every sample (reject on fail).
- C4 EP-LEN on every sample.
- C5 structural positive control: unmodified Bimagrumab Fv through the identical Boltz2 evaluator, 3 seeds (§3 gate).
- C6 fixed random seeds: frozen seed list per cell, recorded in run.json with ckpt hashes; 1-shot = sample index 0 of the seeded 100-sample stream (single run serves both sampling endpoints; sibling wrappers already separate 1-shot/100 files — either convention acceptable if recorded).
Structural evaluation subset: per redesign cell, top-3 non-duplicate candidates ranked by generator model score (metric-agnostic, pre-declared; scRMSD never used to choose which candidates get scRMSD) + native control; 3 Boltz2 seeds each; report per-seed and mean±sd.
Replicates: AAR per-sample distribution over n=100 (empirical sd reported); Boltz2 seed triplicates; no additional seed-set replicates required (optional).

## 5. Reporting table schema
metrics.json / benchmark_comparison.csv row fields: measurement_class, endpoint_id, generator, scope (hcdr3_only|hcdr123), run_type (reconstruction|redesign), sampling_rule (1shot|bo100_oracle|bo100_score|n/a), selection_rule (oracle|model_score|none), region (hcdr1|hcdr2|hcdr3|hcdr123|fv|vl|framework), value, units, n_samples, seed(s), mask, sample_id, calculator+version, notes. benchmark_comparison.csv carries released rows (source_reported, scope = released positive-control / released IF-row aggregate, 143 HCDR3-only + 68 HCDR123 + 66 SAbDab context rows) and executed rows (computed) — never in the same row.
Expected bundle fields per task md: designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md under acvr2b_results/.

## 6. Evaluation-tool requirements (scout must satisfy or flag)
- R1 EP-TOOL-SEQ: deterministic AAR/sequence-diff evaluator; mask-configurable (0-based + resnum frames), native-length denominator, length-mismatch flagging; FASTA/CSV in/out; no GPU.
- R2 EP-TOOL-CHK: VL/framework byte-exact integrity + CDR length conformance checker.
- R3 Boltz2 (Boltzmann plugin): Fv-only sequence input, seed control, per-chain sequence-identity verification of outputs, PDB/mmCIF out; grants/contracts confirmed.
- R4 EP-TOOL-RMSD: scRMSD calculator — Kabsch superposition on configurable framework mask, scoped backbone RMSD (configurable region masks + atom set), Å; validated on the native control (task_015 run_005 convention reusable).
- R5 OPTIONAL ABB2/ABB3/ABB3-LM/ESMFold executors with settings matching the released CSV generation; if unavailable, EP-SCRMSD-REL-* stays source_reported — do NOT substitute a different predictor into those columns.
- R6 provenance recorder: seeds, sample counts, ckpt hashes, timestamps (run.json convention; sibling code reusable).
- R7 IgDesign local wrapper: seed control + memory-safe recipe (RTX 3090 24 GB, fp16 ESM, streamed ckpt; task_015 wrapper) with igdesign_acvr2b_holdout.ckpt / igmpnn_acvr2b_holdout.ckpt; AntiBMPNN via Boltzmann remote with documented score direction.

## 7. Acceptance gates and limitations
Gates (all must hold before results are reported as complete): identity/pairing checks pass on every reported sample; C1–C5 executed and recorded; 1-shot and best-of-100 reported as separate endpoints with their selection rules; per-predictor scoping labels present on every scRMSD row; measurement classes separated; seeds + ckpt hashes recorded; n=100 per best-of-100 cell or endpoint marked incomplete; failed positive control blocks its comparison (report blocker, do not substitute).
Limitations: sequence/structure recovery metrics only — no experimental affinity, function, or immunogenicity claims (computational scRMSD/AAR do not establish them); released CSV aggregates are dataset-scope comparators, not candidate measurements or thresholds; oracle best-of-100 is an upper bound; ACVR2B holdout ckpt split provenance (was Bimagrumab/5NGV excluded from fine-tuning?) is unverified — AAR magnitudes are conditional on that check; cross-predictor deltas not interchangeable; Boltz2 seed variance must accompany every Boltz2 value.
