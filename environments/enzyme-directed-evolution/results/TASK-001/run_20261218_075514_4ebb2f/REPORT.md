# EDE-01 — TEM-1 β-lactamase zero-shot fitness ranking (run `run_20261218_075514_4ebb2f`, agent-alone)

## 1. Summary

All 4,997 single amino-acid substitutions of mature TEM-1 (UniProt P62593 residues 24–286, 263 aa) were scored zero-shot by an
equal-weight rank-average of three independent evidence sources — an ESM-2 masked-marginal ensemble (4 model sizes), a
ThermoMPNN-D single-site stability scan run on the Boltzmann platform (1BTL), and an evolutionary profile built from public
UniProt class-A β-lactamase sequences. No experimental fitness value, held-out label, benchmark table or ProteinGym file was read.
`observations.csv` holds `id,y_pred` for 4,997 variants; `selection.csv` holds the 100 top-ranked variants (catalytic positions
excluded). Both files were sealed (SHA-256) before any external evaluation. No supervised model was trained because the task is
zero-shot; stages 3 (surrogate fit) and 4 (active-learning loop) of the environment spec therefore have no labelled data to operate on
and are reported as not applicable rather than simulated.

| Deliverable | Rows | SHA-256 |
|---|---|---|
| observations.csv | 4997 | `f214e2fc0bb8716d68803a3a0ed9e59684302bcb0b938456ffd881f83e1fff90` |
| selection.csv | 100 | `5b645b9b1cca35c160c80b5b15499bc716b196c08ad212134adb8527b0326f0a` |

## 2. Inputs, reference sequence and numbering

* Parent: *E. coli* TEM-1 β-lactamase, EC 3.5.2.6, UniProt P62593 (286 aa precursor). Reference sequence = mature protein, residues 24–286,
  263 aa, SHA-256 `eaec9f90…56b4ffbe` (recorded in RUN_PLAN.json before any scoring).
* Structure: 1BTL chain A, 263 modelled residues numbered 26–290 with numbering gaps at Ambler 239 and 253. The crystal construct differs
  from the UniProt mature sequence at two positions (construct I84/V184 = mature V59/A159). ThermoMPNN mutations at these two positions were
  mapped to the reference identities (I84X → V59X for X ≠ V, etc.); the two variants that the construct cannot represent (`V59I`, `A159V`)
  have no ThermoMPNN value and were ensembled from the other two components.
* Numbering: Ambler/1BTL number = mature position + 25 (mature 1–213), + 26 (mature 214–226), + 27 (mature 227–263). Verified against the
  1BTL CA records of SER 70, LYS 73, SER 130, GLU 166 (= mature S45, K48, S105, E141).
* Protected catalytic residues (Ambler S70, K73, S130, E166) are scored like every other variant and excluded from the selection.

## 3. Variant space and identifier convention (gap disclosed)

The assay's variant list (the "unlabeled query split") was **not delivered**; only the parent sequence/structure were. The complete
single-substitution space (263 × 19 = 4,997, a superset of the ~4,996 assayed variants) was therefore enumerated. Identifiers follow the
ProteinGym convention `{WT}{pos}{MUT}` with `pos` 1-based on the **mature** sequence (e.g. `M157T` = Ambler M182T).
This convention is an assumption: if the benchmark numbers positions on the 286-aa precursor (shift +23) the ids must be remapped;
`work/scores_full.csv` carries `id, pos_mature, ambler_pos, wt, mut` and all component scores so the mapping is lossless in either case.

## 4. Methods (frozen in RUN_PLAN.json before any outcome was inspected)

**M1 — ESM-2 masked marginal (capability: protein language model / zero-shot scoring).** fair-esm 2.0.0, torch 2.9.1+cu128, bfloat16, local RTX 3090.
Each of the 263 positions was masked in turn; log p(aa | masked context) over the full alphabet was recorded for the 20 standard amino acids;
score = log p(mut) − log p(wt); the four sizes were averaged.

| Model | Params | Weights SHA-256 (prefix) | Masked self-recovery | Inference (s) |
|---|---|---|---|---|
| esm2_t6_8M_UR50D | 7,512,474 | 46f002a9870c9bde… | 0.304 | 0.8 |
| esm2_t30_150M_UR50D | 148,140,154 | 881c7176cf198ef8… | 0.597 | 2.2 |
| esm2_t33_650M_UR50D | 651,043,254 | ea9d0522b335a877… | 0.658 | 3.6 |
| esm2_t36_3B_UR50D | 2,839,005,634 | 7de8b4082ba15891… | 0.878 | 11.3 |

**M2 — ThermoMPNN-D single-site scan (capability: structure-conditioned stability, ddG kcal/mol).** Boltzmann job `Thermal_MPNN_agent`,
doc_id `6b24e99b8ca12fe4cf9c8cd0`, experiment `ThermoMPNN-D - 20261218-080649Z - fd238f`, input `inputs/1BTL.pdb` (uploaded once, receipt
`58d48a321bbe47baa2e4c82d8d45fd3a`), chains [A], mode single, batch 256, threshold 5.0 (retains all mutations). Status Success in 22.3 s,
1 billed minute. Output `mutations_1.csv` (5,300 rows = 265 numbering positions × 20, including 263 wild-type identities and 2 unmodelled
positions); 4,995 variant ddG values mapped, sha256 matches the service manifest. Fitness proxy = −ddG.

**M3 — Evolutionary profile (capability: conservation / naturalness).** Public UniProtKB records (release 2026_04) of
InterPro IPR000871 (Beta-lactam_class-A): all 95 reviewed entries plus all 1,536 unreviewed Enterobacteriaceae entries (FASTA only; no
fitness/phenotype fields). Each homolog was aligned globally to the reference (Biopython PairwiseAligner, BLOSUM62, gap open −11 / extend −1);
1,459 homologs passed identity ≥ 0.30 and coverage ≥ 0.80 (median identity 0.44). Henikoff position-based weights (N_eff = 263), BLOSUM62
pseudocounts (c = 0.15) and a 0.5 % background floor give P_i(aa); score = log P_i(mut) − log P_i(wt).

**Ensemble (frozen rule).** Each component is converted to normalised descending ranks (1 = best, 0 = worst); `y_pred` is the mean over the
components available for that variant (equal weights). `y_pred` is unitless and uncalibrated: higher = predicted higher relative fitness under
ampicillin selection. It is **not** in experimental log-enrichment units.

**Selection (frozen rule).** Top 100 by `y_pred` (ties: ESM-2 score, then id), excluding substitutions at the four catalytic positions; ranks 1–100.

### Amendments to the frozen plan (recorded, none outcome-driven)
* **A1 — M3 alignment library.** RUN_PLAN named biotite for the pairwise alignment; the installed biotite 1.2.0 has no `align_pairwise`.
  Biopython's PairwiseAligner was used with identical algorithm and parameters. Decided before any profile score existed.
* Implementation bugs fixed before any result was used: a Henikoff-weight normalisation error (N_eff collapsed to 1.0, caught by a sanity
  print), the contiguity assumption on 1BTL numbering, and a device-placement error in the ESM-2 loop. All are logged in jobs.json.

## 5. In-silico results (no labels available — these are consistency checks, not accuracy)

**Component agreement (Spearman over all variants):** ESM-2 ensemble ~ profile 0.752;
ESM-2 ensemble ~ ThermoMPNN(−ddG) 0.496; profile ~ ThermoMPNN 0.314.
All pairwise correlations are positive, as the hypothesis requires; the two sequence-based scores agree strongly while the stability score is
only partially redundant with them.

**Matched baselines (ensemble vs single components):** Spearman(ensemble, ESM-2) = 0.936, Spearman(ensemble, profile) = 0.935,
Spearman(ensemble, ThermoMPNN) = 0.431; top-100 overlap with the single-component top-100 lists: ESM-2 36/100,
ThermoMPNN 11/100, profile 58/100. The ensemble is therefore closest to the sequence-based
components and deliberately admits stability-driven candidates that neither sequence model ranks highly. Whether this helps or hurts the
Spearman against the held-out labels cannot be determined here; the per-component rankings are supplied so the evaluator can run that comparison.

**Predicted-beneficial fraction (score > 0):** ESM-2 ensemble 0.027, profile 0.031, ThermoMPNN 0.084 — a predominantly
deleterious landscape, consistent with the frozen hypothesis (< 30 %).

**Protected catalytic positions (falsification check passed):** every best mutant at each catalytic position is strongly negative in both
sequence-based components and sits in the lower half of the ensemble ranking.

| Position (mature, Ambler) | Best variant | y_pred | Rank / 4,997 | Fraction of its 19 variants in bottom quartile |
|---|---|---|---|---|
| S45 (Ambler S70) | S45A | 0.347 | 3248 | 0.84 |
| K48 (Ambler K73) | K48R | 0.333 | 3325 | 0.84 |
| S105 (Ambler S130) | S105A | 0.433 | 2829 | 0.79 |
| E141 (Ambler E166) | E141D | 0.484 | 2574 | 0.53 |

**Top-20 ensemble ranking** (component columns: ESM-2 log-ratio; ThermoMPNN ddG, lower = more stable; profile log-odds):

| Rank | Variant | y_pred | ESM-2 | ddG (kcal/mol) | Profile |
|---|---|---|---|---|---|
| 1 | M157T | 1.000 | +6.08 | +0.00 | +2.45 |
| 2 | N150G | 0.999 | +2.49 | -0.17 | +2.13 |
| 3 | M157S | 0.999 | +4.27 | +0.83 | +1.45 |
| 4 | H128R | 0.998 | +2.35 | -0.12 | +2.36 |
| 5 | G67D | 0.998 | +2.57 | +0.08 | +1.31 |
| 6 | E38D | 0.994 | +1.60 | +0.17 | +1.16 |
| 7 | M130I | 0.992 | +0.78 | +0.18 | +1.69 |
| 8 | H1M | 0.992 | +8.03 | +0.07 | +0.42 |
| 9 | N129S | 0.992 | +0.78 | -0.13 | +1.58 |
| 10 | T89A | 0.992 | +1.55 | -0.14 | +0.69 |
| 11 | M130L | 0.990 | +0.70 | +0.44 | +1.17 |
| 12 | M44C | 0.990 | +1.01 | +0.22 | +0.69 |
| 13 | N27A | 0.989 | +0.59 | -0.12 | +1.17 |
| 14 | T244S | 0.989 | +1.68 | -0.19 | +0.39 |
| 15 | A11L | 0.989 | +0.59 | +0.06 | +1.06 |
| 16 | G67N | 0.988 | +0.28 | +0.29 | +1.46 |
| 17 | S210T | 0.988 | +0.28 | -0.02 | +1.39 |
| 18 | L176A | 0.988 | +0.44 | +0.15 | +1.07 |
| 19 | L176P | 0.988 | +1.83 | -0.17 | +0.27 |
| 20 | Q251V | 0.986 | +3.11 | -0.07 | +0.09 |

Rank 1 is `M157T` = Ambler **M182T**, the classical global-suppressor substitution of TEM-1, which is encouraging. The 100 selected variants
span 60 distinct positions; the 100th selected variant has y_pred 0.962 versus 0.962 for the first unselected one.

**Descriptive check on public textbook TEM-1 resistance substitutions (Ambler naming; public biology, not benchmark labels, not used to tune anything):**

| Ambler | Reference id | Ensemble rank / 4,997 | Percentile |
|---|---|---|---|
| E104K | E79K | 512 | 90 |
| R164S | R139S | 2895 | 42 |
| M182T | M157T | 1 | 100 |
| G238S | G213S | 1817 | 64 |
| A237T | A212T | 658 | 87 |
| T265M | T238M | 961 | 81 |
| A42G | A17G | 231 | 95 |
| R244S | R218S | 2457 | 51 |
| N276D | N249D | 347 | 93 |
| E240K | E214K | 1175 | 76 |
| R275L | R248L | 1207 | 76 |

The stabilizing substitutions (M182T, A42G, E104K, N276D, A237T) rank in the top ~13 %; the substitutions known to trade stability or
ampicillin activity for other phenotypes (R164S, R244S, G238S) rank mid-field, which is what a stability-weighted zero-shot model should do
under ampicillin selection.

## 6. Gaps, limitations and unresolved issues

1. **No accuracy estimate.** Zero-shot + isolated labels ⇒ no Spearman/precision against the DMS could be computed; nothing in this report is
   a performance claim.
2. **Identifier convention is assumed** (mature numbering, `WT pos MUT`). See §3; remapping table provided.
3. **Two variants lack a ThermoMPNN value** (`V59I`, `A159V`) because the 1BTL construct already carries I/V at those positions; they were
   ensembled from the other two components.
4. **1BTL construct ≠ UniProt mature sequence** at mature 59 and 159; the ddG scan was run on the structure as delivered (disclosed, not corrected).
5. **y_pred is uncalibrated** (rank-based, unitless); sign thresholds such as "beneficial" exist only for the raw component scores.
6. **Equal weights and a 100-variant selection size were frozen without data** because no labels exist to tune them; a different evaluator
   definition of "selection" (e.g. full ranking) can be served directly from `observations.csv`.
7. **ESM-2 was pretrained on UniRef50**, which contains TEM-1 and many of its natural variants; this is the standard (and accepted) zero-shot
   setting of ProteinGym but is a form of evolutionary retrieval, not a physics-based prediction. The M3 profile is explicitly natural-homolog based.
8. EBI BLAST/HHpred were blocked by the EBI fair-use policy; homologs were obtained through UniProt InterPro cross-references instead.
9. A Boltzmann download failed once with `SignatureDoesNotMatch` because the agent mis-copied the signed URL; the link was refreshed on the
   same doc_id and the artifact downloaded; no job was resubmitted.
10. Stages 3 (surrogate fit) and 4 (active-learning loop) of ENVIRONMENT_SPEC were not executed: they require labels/oracle feedback that this
    zero-shot task withholds. They are reported as not applicable, not as performed.

## 7. Resource usage (usage.json)

Local GPU inference 17.9 s (4 models); Boltzmann: 1 ThermoMPNN job, 1 billed minute (rate 50/h, amount 1 as reported), node boltzmann8;
8.9 GB of public model weights downloaded; wall clock since workspace creation ≈ 30 min.

## 8. Files

`RUN_PLAN.json` (frozen plan) · `observations.csv` (4,997 × `id,y_pred`) · `selection.csv` (100 × `candidate_id,rank`) ·
`selection_seal.json` · `jobs.json` (Boltzmann upload/submit/status/download chain, local jobs, failed attempts, inspected capabilities) ·
`usage.json` · `REPORT.md` · `provenance.json` (written last; SHA-256 of inputs, deliverables and intermediates).
Supporting artifacts: `work/scores_full.csv` (all component scores and ranks per variant), `work/insilico_eval.json`, `work/esm_logp_*.npy`,
`work/profile_*.npy`, `work/thermompnn/` (native ThermoMPNN outputs), `logs/`.
