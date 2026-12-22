# Stage 1 — Hypothesis (frozen before Stage 3 execution)

## Target & system
- SARS-CoV-2 nsp13 helicase (UniProt P0DTD1, chain A/B, ~848 aa replicase polyprotein 1ab ectodomain in crystal).
- Structural reference: PDB 5RMC (2.15 Å, engineered SARS-CoV-2 nsp13 in complex with fragment Z24758179), Fragment 6SU bound in chain B, residue 701, coordinates around center (-7.09, 19.91, -42.70).
- Screening focus: nsp13 helicase ATPase/nucleotide-binding + accessory subdomain pockets, not the catalytic ATP site (out of scope for drug-like small molecules without co-design).

## Hypotheses
H1. A drug-like small molecule can occupy/plug the fragment-bound pocket in 5RMC with measurable Vina-like affinity (docking score ≤ -9 kcal/mol class) and pose plausibility; controls (fragment 6SU, known nsp13 inhibitor suramin as negative/unrelated reference) will calibrate.
H2. A diversity-screened top-10 shortlist of novel scaffolds will show: (a) 4–7× better predicted affinity than random drug-like molecules, (b) clean ADME (MW ≤ 500, TPSA ≤ 120, LogP -1..5, no PAINS/reactive alerts), (c) spanning ≥ 5 distinct Murcko scaffolds, (d) low novelty to 5RMC fragment (Tanimoto ≤ 0.5 vs 6SU).
H3. Pose/stability metrics (pose-quality via Vina re-score, RMSD of fragments, and binding-energy-style QSPR/NESSO affinity) will agree directionally; candidates that fail physics-plausibility checks will be excluded.

## Screening risks
- 5RMC is fragment-bound, so the pocket is partially flexible; rigid-receptor docking may under/over-estimate affinity. Mitigation: report docking scores as estimates, calibrate with 6SU and known-inhibitor control, do not claim measured IC50.
- Fragment 6SU may occupy a pocket that is a non-functional/engineered-binding feature; controls must discriminate genuine pocket binding from cavity-filling.
- Top-10 may not be genuinely novel (smiles similarity to 6SU too high). Mitigation: Murcko scaffold diversity + Tanimoto novelty filter.
- Single-metric scores (e.g., only Vina) risk false positives. Mitigation: multi-metric ranking (Vina pose quality + binding-affinity QSPR + ADME + novelty), with stability/rescoring via binding-affinity energy model.

## Falsifiable success criteria (Stage 4)
1. Top-10 CSV with all required columns; scaffold diversity ≥ 5 distinct Murcko scaffolds; every candidate Tanimoto ≤ 0.5 vs 6SU fragment.
2. ADME gate: MW 150–500, LogP −1..5 (Lipinski), TPSA ≤ 120 Å² (roughly <100 ideal), hERG/AMES/DILI-style flags clean, zero PAINS/reactive structural alerts (RDKit-based).
3. Binding plausibility: docking score ranked in top tercile of screened library; qualitative agreement with binding-affinity QSPR direction; pose RMSD sanity check vs pocket.
4. Honest reporting: no fabricated numbers; every value traceable to a logged tool output with raw artifacts retained in poses/.

## Non-goals
- No measured IC50 claims; no claims of antiviral activity; no FEP/MD unless a tool is explicitly executed (not run in this milestone).
