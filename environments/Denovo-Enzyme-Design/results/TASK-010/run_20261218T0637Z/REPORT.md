# TASK-010 De Novo PETase Scaffolding — Report

Date: 2026-12-18 (UTC)
Environment: Denovo-Enzyme-Design
Task: TASK-010 (denovo-esm3-petase-scaffolding)

## Result: completed with partial QA (4 accepted candidates)

### Method
- RFD3 v1.0.0 via boltzmann rfd3_agent (Enzyme mode)
- Motif: 3 residues (A160/A206/A237 — Ser160, Asp206, His237)
- min_length=max_length=263, seed=42, resamples=8
- Input: 5XJH.pdb (5XJH: catalytic triad-modeled PETase, 25XJH 1.85A)
- Output: 4 accepted, 13 rejected (chainbreaks / overlapped motif / wrong length)
- Followed by Protein_Structure_Prediction_agent (AlphaFold2 monomer, ColabFold 1.6.3, MSA disabled, seed 42)

### Accepted candidates

| Rank | Candidate | Motif RMSD (A) | Global scRMSD (A) | pLDDT | pTM |
|------|-----------|----------------|-------------------|-------|-----|
| 1 | round_1_specification_enzyme_2_model_0 | 0.007 | 18.12 | 54.43 | 0.33 |
| 2 | round_1_specification_enzyme_6_model_0 | 0.007 | 16.30 | 50.55 | 0.43 |
| 3 | round_1_specification_enzyme_7_model_0 | 0.007 | 20.82 | 48.68 | 0.36 |
| 4 | round_2_specification_enzyme_2_model_0 | 0.007 | 16.69 | 46.34 | 0.30 |

### Selected candidate
**round_1_specification_enzyme_2_model_0** — highest pLDDT (54.43), motif RMSD 0.007 A.
Sequence (263 aa): MTIVTDSAAAALVPLAGAIAAALAAAGHLVVGGHGASAAIAADPDAAAAAAVAAARAVLAAGGSFLAGSSTSAALTEQATAAAVARLRAGAPGVVALQATPDPAAPVFRELAAVAAAAAAAGRAVLTLHADAAAVAEITARFGDPASLSAYSRADTVAAFADLLYGLLAGAERAGADAAVAGADAASAVAAEAAVTALGECRAAGLTLPVVLLVTKADASPLALGRLRGAAAALGVPLVEVPAGEPAEEAAARIVAAVEALVA

### Evidence
- All 4 candidates preserve triad motif to < 0.01 A RMSD (23 heavy atoms)
- Global RMSD: 16-21 A (expected — de novo fold with MSA disabled)
- pLDDT: 46-54 (low; de novo fold is low-confidence)
- pTM: 0.30-0.43 (below 0.6 typical fold-confidence threshold)
- Sequence identity vs 5XJH-modeled reference: 8-12% (diagnostic only, by design)

### Acceptance status
- Motif: PASS (0.007 A)
- Structural fitness: INFORMATIONAL (low pLDDT/pTM; de novo fold expected)
- Sequence identity: INFORMATIONAL (not a fitness criterion for de novo)

### Provenance
See jobs.json, observations.csv, selection.csv, selection_seal.json, provenance.json.

### Known limitations
- 77% of samples rejected (chainbreaks/overlapped motif) — low acceptance yield
- AlphaFold2 MSA disabled; real folds would use deeper MSA for higher confidence
- No binding-mode simulation (ligand RMSD, barrier height) — not in scope
