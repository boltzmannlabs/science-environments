# EnzyArena-style zero-shot vs supervised consensus — CalB single-substitution ranking

Task: `task_013_enzyarena_zero_shot_vs_supervised_consensu` (parent delivered; evaluation labels WITHHELD).
Run: `run_20261222_122651_c108be`, approach `agent-alone`. Written 2026-12-22T12:48:44.412669+00:00.

## 1. Question and hypothesis

EnzyArena (Zeng et al., JCIM 2026; bioRxiv 2026.03.29.715152) benchmarked 10 protein models on
1,999 CalB mutagenesis variants (332 mutagenesis sets, 6 assay conditions) and found that
zero-shot protein-language-model rankings generalize better than supervised kinetic-parameter
predictors, and that consensus ensembling improves precision for beneficial-mutant identification.
This run reproduces the strategy contrast in silico on the delivered CalB bundle without labels:

H: a zero-shot PLM ensemble (M1) and a supervised kinetic predictor (M2, CatPred) make different
variant rankings; their equal-weight consensus (with a ThermoMPNN-D stability arm M3) concentrates
the predicted-beneficial set in a top-5% band; all comparisons are label-free consistency checks.

## 2. Parent bundle and numbering reconciliation (frozen in RUN_PLAN.json before scoring)

- UniProt P41365 (LIPB_MOEAN), *Moesziomyces antarcticus* lipase B (CalB), EC 3.1.1.3.
- Delivered precursor FASTA is 342 aa; the mature chain is NOT at a
  guessed offset: it was derived as the exact substring match of `inputs/1TCA.fasta` inside the
  precursor — offset 25 (0-based), i.e. mature =
  precursor positions 26-342.
  Verification (all true): mature == 1TCA FASTA; 1TCA PDB chain A sequence == mature; PDB CA
  numbering 1-317 == mature numbering; catalytic triad identity Ser105/Asp187/His224 confirmed
  by residue match in the mature frame. An initial assumption of a 17-residue signal peptide was
  caught and corrected by this check before any score was computed (recorded in work history).
- Substrate: 4-nitrophenyl butanoate, SMILES `CCCC(=O)Oc1ccc([N+](=O)[O-])cc1` (from manifest).
- Protected positions: S105, D187, H224 — scored like all variants, excluded from final selection.
- Construct caveat: no experimental construct or assay conditions were delivered with the bundle;
  numbering was reconciled structurally/sequentially instead (honest gap, §7).

## 3. Frozen design (before outcome inspection)

- Panel: all 317 x 19 = 6,023 single substitutions on the mature reference, ProteinGym-style ids
  `{WT}{pos}{MUT}` (1-based mature numbering); remap table `work/variants_remap.csv`
  (pos_ref -> precursor pos = pos+25, PDB pos).
- Arms:
  - M1 zero-shot PLM ensemble — ESM-1v 650M + ESM-2 150M/650M/3B, masked-marginal log-ratios
    logP(mut)-logP(wt), local RTX 3090, fp32, cached checkpoints (hashes in jobs.json).
    ESM-1v included because EnzyArena's strongest zero-shot model was ESM-1v.
  - M2 supervised kinetics — Boltzmann CatPred (doc 6b2a6ebce4fbeaf68784087c), modes kcat+km,
    seed 42, all 6,023 variants + PARENT baseline row in one job. Primary score: predicted kcat.
  - M3 stability proxy — Boltzmann ThermoMPNN-D (doc 6b2a6ec9ba4070f0bc7af7d7), mode=single on
    1TCA chain A, full 317x20 scan; score = -ddG.
- Consensus: y_pred = equal-weight mean of per-component rank percentiles (1 = best), higher =
  better, unitless. label_pred = 1 iff y_pred >= panel p95 (frozen rule; mostly-deleterious
  landscape expectation). Selection: top 5 by y_pred (ties: M1 desc, id asc), protected positions
  excluded. All rules frozen in RUN_PLAN.json prior to scoring.

## 4. Results

Panel scored: 6,023/6,023 (no missing components; every variant has M1, M2, M3 finite).

### 4.1 Top 5 selections (sealed before any external evaluation)

| rank | id | y_pred | M1 (ESM log-ratio) | M2 (CatPred kcat, s^-1) | M3 (-ddG, kcal/mol) |
|---|---|---|---|---|---|
| 1 | N181S | 0.9856 | +2.00 | 69.0 | +0.24 |
| 2 | M83L | 0.9756 | +2.62 | 59.9 | +0.25 |
| 3 | N181T | 0.9739 | +0.75 | 61.7 | +0.78 |
| 4 | N181V | 0.9620 | +0.09 | 93.2 | +0.62 |
| 5 | Q175A | 0.9377 | +2.63 | 56.9 | +0.28 |

Selection seal: selection_sha256 = e17ea0e46af3fbca618cf9476a60bb5d7cb58f57680b3c46def2819462d7028d (selection_seal.json).
Note: N181 is 6 residues from catalytic Asp187; top hits are not triad residues (protection rule
applied). These are in-silico predictions only — no experimental activity is claimed.

### 4.2 Arm-level statistics (label-free)

- CatPred parent baseline (same job, same substrate): kcat 55.519 s^-1,
  km 0.369 mM, kcat/km 150.5 s^-1/mM.
- 41.8% of panel variants have predicted kcat above the parent
  prediction; CatPred kcat range across the panel: 32.8-93.2 s^-1 (median
  55.2) — the supervised arm is comparatively flat.
- M1: 11.8% of variants positive (predicted neutral/beneficial),
  panel mean -2.98; catalytic-triad substitutions mean -10.28
  (strongly deleterious — independent confirmation that numbering/indexing are correct).
- M3 at catalytic positions: mean -ddG -1.65 (destabilizing),
  consistent with the triad being structurally load-bearing.
- Cross-arm rank agreement (Spearman, whole panel): M1-M2 0.097,
  M1-M3 0.320, M2-M3 -0.050.
  Top-50 set overlap M1 vs M2: 0 ids (none).
- label_pred=1 count: 302 of 6,023
  (5.01%; p95 threshold y_pred 0.7895).

### 4.3 Zero-shot vs supervised — what this run can and cannot say

The two strategy arms agree weakly (Spearman 0.097; top-50 overlap
0/50): they are genuinely different ranking hypotheses, mirroring EnzyArena's
observation that supervised kinetic predictors and PLM zero-shot scores capture different signal.
Because the parent task withheld labels, NO accuracy/precision comparison between the arms is
possible in this run; any such statement would be fabrication. The EnzyArena conclusion
(zero-shot generalizes better) is cited as motivation, not re-derived here.

### 4.4 Model self-recovery (honest reporting)

Masked-marginal self-recovery (argmax over 20 standard aa == wt): ESM-1v 650M 0.309,
ESM-2 150M 0.363, ESM-2 650M 0.479, ESM-2 3B 0.483.
The skill's reference expectations (TEM-1) are 0.30/0.60/0.66/0.88 for 8M/150M/650M/3B; the
CalB values are lower (self-recovery is protein- and protocol-dependent) but monotonic in model
size. The skill's orientation/wiring checks all pass: predicted-beneficial fraction 11.8% (< 30%
error threshold), no inter-arm Spearman near 1.0, and catalytic-triad substitutions strongly
deleterious (mean M1 -10.28 vs panel -2.98).
The lower-than-reference recovery on this protein is recorded as an observed deviation, not
explained away.

## 5. Failures and corrections (full ledger in jobs.json)

1. Numbering: initial mature-offset assumption (precursor[17:]) failed the triad check; corrected
   to the empirically verified substring offset before any scoring. No scores were produced under
   the wrong frame.
2. ESM bf16: fair-esm 2.0.0 + torch 2.9.1 raised a layer_norm dtype RuntimeError in bf16; first
   background run aborted, corrected to fp32, re-run completed. No partial results were used.
3. No Boltzmann submission failed; both jobs succeeded on the first attempt.

## 6. Budget and usage

- Boltzmann submissions: 2 of 60 cap (catpred_agent 9 units, Thermal_MPNN_agent 1 unit; total 10).
- Local: RTX 3090, 238.0s total ESM inference across 4 models.
- Full detail: usage.json, jobs.json.

## 7. Limitations and honest gaps

- No ground truth: labels withheld by the parent task; all rankings are predictions, not validated.
- EnzyArena reproduction is partial: the benchmark's 332 mutagenesis sets / 6 assay conditions,
  matched-condition subsets, and model leaderboard are not reconstructible from the delivered
  bundle. CatPred accepts no pH/temperature conditioning, so condition matching is impossible.
- CatPred's flat kcat distribution (parent ~55 s^-1, 42% of variants above it) means the supervised
  arm contributes little discrimination on this panel; this is a property of the predictor, not a
  scoring error.
- Pretrained ESM saw UniRef50 (contains the parent and many natural variants): standard zero-shot
  setting, but not physics-based — leakage-style caveats apply as in the source literature.
- ThermoMPNN-D is a stability model used as a descriptive arm only (EnzyArena found stability
  predictors weak on mutagenesis data); it is not validated against any CalB melting data here.
- ESM self-recovery on CalB (0.31-0.48) is below the skill's TEM-1 reference values
  (0.30/0.60/0.66/0.88); monotonic ordering holds and all orientation checks pass (§4.4).
- ID convention (`{WT}{pos}{MUT}` on mature numbering) is an assumption; the benchmark's own
  variant naming was not delivered.

## 8. Deliverables

RUN_PLAN.json (frozen pre-score), observations.csv (6,023 rows; manifest columns id,y_pred,label_pred
first, then parentage/remap/raw component scores/ranks/status), selection.csv (5 rows:
candidate_id,rank,sequence_sha256), selection_seal.json (pre-evaluation seal), jobs.json (full
execution ledger incl. failures), usage.json, REPORT.md, provenance.json (SHA-256 manifest).
Evidence kept under structure_evidence/thermompnn_single/ and work/ (remap table, CatPred output,
ESM log-probability arrays, parent baseline, label-free checks).
