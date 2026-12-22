# Execution Log — De Novo Lead Optimization for MCL1 Inhibitors

## Step 1: Environment and skill check
RDKit, pandas, numpy, scipy, sklearn import OK. rdkit + boltzmann:tools skills loaded.

## Step 2: MCL1 reference literature
Web searches yielded SMILES/potency for S63845 (Kd 0.19 nM), MIK665/S64315 (IC50 1.81 nM),
A-1210477 (Ki 0.454 nM), MIM1 (IC50 4.7 uM). Reference set saved to data/reference_molecules.csv.

## Step 3: MCL1 sequence
Downloaded from UniProt Q07820 (HTTP 200). Stored in mcl1_sequence.fasta and mcl1_sequence.seq.
Sequence length 350 (per concatenation); raw FASTA includes line breaks.

## Step 4: Descriptor table for references
Computed MW, LogP, HBD, HBA, RotB, TPSA, QED for all 4 references.
All literature-style references exceed the MW<=500 gate (830-875 Da). R4 MIM1 passes.

## Step 5: Rule-based perturbation engine
Wrote scripts/perturb.py (rule-based aromatic substitution, aniline swaps, etc.).
Verified aromatic substitution correctness (toluene + F -> Cc1ccccc1F).
Result: 2,767 R1 truncation variants, 2,876 R2 truncation variants, 794 R4 MIM1 variants.

## Step 6: R1/R2 truncation (drug-likeness)
R1: dropped piperazine tail + phenyl CH2-pyrazole + CF3 (via direct RWMol removal).
New SMILES: Cc1c(Cl)cccc1-c1c(-c2ccc(F)o2)sc2ncnc(O[C@H](C)C(=O)O)c12
New MW: 432.9, QED: 0.443, LogP: 5.57.
R2: similar truncation; MW: 442.9, QED: 0.411, LogP: 5.98.
R3: left as-is (MW 850) but flagged unusable for drug-likeness; 0 variants in preferred set.

## Step 7: Variant filtering
6437 variants generated, 314 single-fragment property-pass candidates
(MW 150-500, LogP 0-5, HBD 0-5, HBA 0-10, RotB 0-10, TPSA 20-140, QED >= 0.4, sim >= 0.4).
Preferred tier (QED >= 0.5): 119 candidates.

## Step 8: Boltzmann prediction (job 6b2240eae8c6aac9f117a78f)
Top 50 by QED (MLC-0001..0050) prepared. CSV: data/boltzmann_ic50_input.csv.
Upload accepted (partial validation: SEQUENCES not independently verified; user approved).
Submission accepted. Status: Success after 1 min 19 s. Result downloaded.
Data: pIC50 range 4.906-5.296; mean 4.973; max 5.296.

## Step 9: Results integration
Merged predicted pIC50/IC50_nM with candidate IDs and properties.
Comparison vs R4 measured pIC50 (5.328): all 50 candidates WORSE (mean delta = -0.355).
No candidate beats the R4 reference by the required 0.5-log increase.

## Step 10: Deliverables saved
hypothesis_generation.md, research_strategy.md, dataset_manifest.md,
data_quality_report.md (in this directory), reference_molecules.csv,
optimized_molecules.csv/.sdf, molecular_validity_and_novelty.csv,
physicochemical_properties.csv, binding_affinity_predictions.csv,
structural_similarity_analysis.csv, parent_vs_optimized_comparison.csv,
final_candidate_ranking.csv, hypothesis_evaluation.md, execution_log.md,
final_research_report.md (this file's sibling; see final_research_report.md).

## Risks and limitations
- References R1/R2/R3 are too large to satisfy drug-likeness; truncation is a
  heuristic, and the hinge motif is preserved but side-chain binding interactions may
  have been lost.
- Boltzmann's global_ic50 is a global model; R4 MIM1 is in-distribution. The model
  returns modest pIC50 (~5) for all MIM1-like compounds; the published R4 IC50 is
  4.7 uM (pIC50 5.33), in line with the prediction.
- The R1 (S63845) and R2 (MIK665) truncated references have NO measured potency after
  truncation — truncation introduces an unverified assumption that the pharmacophore
  is retained.
- Boltzmann file upload accepted with SEQUENCES semantics not independently verified.
  Protein sequence is correct (MCL1, Q07820) but protein semantics were unverified
  by the generic parser. The user approved best-effort submission.
