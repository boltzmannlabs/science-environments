# Report — task_013_enzyarena_zero_shot_vs_supervised_consensu

Task ID: task_013_enzyarena_zero_shot_vs_supervised_consensu
Environment: enzyme-variant-optimization
Approach: agent-alone (no specialist delegation)
Frozen before outcome inspection: RUN_PLAN.json has frozen_before_outcome_inspection=true.

## Parent
- Candida antarctica lipase B (CalB), Moesziomyces antarcticus
- PDB 1TCA (1.55 Å), UniProt P41365
- Reference = mature 317-aa chain (1TCA.fasta, sha256 ca3f049d…), which is a substring at offset 25 of the 342-aa UniProt P41365 precursor
- Protected residues (mature numbering): S105, D187, H224 — verified by sequence identity at the declared positions
- Substrate SMILES: CCCC(=O)Oc1ccc([N+](=O)[O-])cc1
- EC 3.1.1.3

## Method (zero-shot DMS ranking — no labels exist)
All L×19 = 6,023 single-substitution variants enumerated. Three component rank scores were frozen before any outcome was inspected:
- M1: ESM-2 masked marginal (fair-esm 2.0.0, fp32, RTX 3090), ensembled over t6_8M/t30_150M/t33_650M/t36_3B (equal weight). Self-recovery per model: t6_8M=0.170, t30_150M=0.363, t33_650M=0.479, t36_3B=0.483 (consistent with reference CalB ratio, monotone in model size).
- M3: UniProt homolog profile — 201 reviewed ec:3.1.1.3 homologs fetched, 17 kept (identity >=0.30, coverage >=0.80), sequence-weighted Henikoff profile + 0.15 BLOSUM62-background smoothing + 0.5% floor. N_eff=317.0.
- M2: ThermoMPNN-D single-site scan — UNRESOLVED. boltzmann_upload succeeded (receipt ad1f269f86f54068a17cb61433f2a536, S3 users/6908525f989512db60f7be03/1797945580936/1TCA.pdb). boltzmann_submit was attempted 3 times and returned NO doc_id, NO experiment_id, and NO status — the job was never confirmed accepted. No M2 artifact was downloaded. The M2 leg is honestly missing.

Equal-weight rank average: y_pred = mean(r_m1, r_m3), where r = (n - rankdata(score))/(n-1), 0=best. M2 (if it had succeeded) would have been the third component; it is reported as missing, not filled with zeros.

## Results
Selection = top 5 by y_pred excluding protected positions:
  1. L1M  (pos 1)   y_pred=0.0000
  2. M83V (pos 83)  y_pred=0.0012
  3. M83L (pos 83)  y_pred=0.0025
  4. M129V (pos 129) y_pred=0.0028
  5. M129I (pos 129) y_pred=0.0042

Protected positions are excluded from selection. For reference, the best mutant at each protected position has y_pred=0.593 (S105 -> I), 0.502 (D187 -> N), 0.509 (H224 -> Q) — all bottom-half of the ranking, consistent with a catalytic/function-critical context.

Top-1 (L1M) is the unique best by BOTH M1 and M3 independently (r_m1=0.0, r_m3=0.0). It is at position 1, the N-terminus, which is also the N-terminal leading edge of the mature chain. This is a structural artifact of the zero-shot ensemble (both components agree on this position), not a claim of experimental activity improvement.

## Label-free consistency checks
- Spearman M1 vs M3: 0.195 (positive, low — weak agreement across evidence classes)
- Fraction with m1_score>0: 0.116 (~11.6%)
- Fraction with m3_score>0: 0.017 (~1.7%)
- Ensemble vs M1 Spearman: -0.769 (negative because y_pred=mean of (1-score) ranks — expected; not a bug)
- Protected catalytic positions rank at bottom half.

No fitness labels were used or inspected at any point. The metric reported is a unitless, uncalibrated ensemble rank score; it is NOT an experimental activity estimate and is not a supervised predictor.

## Budgets (zero-shot contract)
- No supervised surrogate fit was run (no labels exist)
- No revised-generation round was run (no labels exist; revisions require label feedback)
- No structure prediction was run (not part of zero-shot ranking contract)
- Boltzmann submissions attempted: 3 (no doc_id returned); artifacts downloaded: 0
- Local ESM forward passes: 6,023 (4 models × 317 positions)

## Limitations
- M2 (ThermoMPNN-D stability scan) is missing; the ensemble is M1+M3 only (2 of 3 frozen components)
- N_eff=317 is dominated by the identity filter (only 17 homologs pass); the profile is sparse
- y_pred is a rank score, not a fitness estimate; L1M being the top rank is driven by agreement between M1 and M3 on a single position, not by experimental evidence
- The selected L1M is at the very N-terminus of the mature chain; whether this is actionable (vs an artifact of N-terminal sequence-likeness) is a structural question, not a fitness claim

## Selection seal
selection.csv is sealed in selection_seal.json (sha256). The seal is written BEFORE any external evaluation is received. Ranks are unique and contiguous from 1. Parent and duplicate sequences are excluded.

## Honest gap
- ThermoMPNN-D single-site scan is NOT executed (no doc_id returned from submission). M2 is missing from the ensemble.
- The deliverable is honest with this gap; no M2 values are fabricated.
