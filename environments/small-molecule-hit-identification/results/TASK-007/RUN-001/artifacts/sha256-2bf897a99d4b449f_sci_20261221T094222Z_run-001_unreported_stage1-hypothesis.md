# Stage 1 — Hypothesis

## Objective
Design and rank a Top-10 shortlist of novel, synthetically tractable, CNS-penetrant, nontoxic small-molecule DYRK1A inhibitors (neurodegeneration/neurology), avoiding the cytotoxicity and MAO-A off-target liabilities of Harmine (`CC1=NC=CC2=C1NC3=C2C=CC(=C3)OC`, MW 212.25).

## Target and reference
- Human DYRK1A (UniProt Q13627), crystal structure PDB 4YLL (DYRK1AA + 10-bromo-substituted 11H-indolo[3,2-c]quinoline-6-carboxylic acid).
- Harmine control compound: potent DYRK1A inhibitor but MAO-A/neurotoxic off-target.
- Off-targets: MAO-A (P21397), CLK1 (P49759), DYRK1B (Q9Y463).

## Hypotheses
H1. De novo scaffolds dissimilar to the β-carboline core can retain DYRK1A ATP-pocket affinity (hinge-binding features: H-bond donor, H-bond acceptor(s), lipophilic core) while lacking the rigid aromatic β-carboline required for MAO-A binding.
H2. CNS-favorable properties (MW ≤ 420, cLogP ~2–4.5, TPSA ≤ 90 Å², HBD ≤ 2, rotatable bonds ≤ 7, no reactive/PAINS alerts) will correlate with predicted CNS penetration (MPO/BBB-like filters) and reduced hERG/AMES/DILI risk.
H3. Selectivity can be improved by screening top candidates against CLK1 and DYRK1B sequences/structures and penalizing compounds predicted to bind them with potency near DYRK1A.
H4. Synthetic feasibility (simple SMILES, ≤ ~2–3 heavy-heteroatom rings, known building blocks, no boron/metalla species) is achievable without sacrificing affinity.

## Selectivity / toxicity risks
- MAO-A inhibition drives neurotoxicity; β-carbolinium forms mimic MAO-A binding. Mitigation: exclude β-carboline/yohimbane/harmine-like cores; penalize strong MAO-A predicted affinity.
- Kinase selectivity: CLK1/DYRK1B potency can be high due to conserved ATP pockets. Mitigation: predicted-affinity selectivity margin requirement (e.g., ≥5-fold lower potency on CLK1/DYRK1B).
- hERG/AMES/DILI: predicted via QSPR heuristics/filters; avoid >1 aromatic ring system with strong lipophilicity, primary amines, etc.
- PAINS/reactive alerts: hard exclusion.

## Falsifiable success criteria (Top-10 shortlist)
1. Novelty: no SMILES ≤ Tanimoto 0.6 vs Harmine and vs each other (distinct scaffolds; at most 2 same-scaffold).
2. DYRK1A: predicted docking score better than Harmine control (or within ~1.5 kcal/mol) and predicted affinity (global_binding_affinity) at least as good as Harmine; physically plausible 4YLL pose inspection.
3. Safety: predicted affinity on MAO-A/CLK1/DYRK1B ≥ 5-fold worse than DYRK1A (or non-detectable); no PAINS; hERG/AMES risk flags absent.
4. CNS: MW ≤ 420; cLogP 1.5–4.5; TPSA ≤ 90; HBD ≤ 2; HBA ≤ 8; rotatable ≤ 7; fractionsp3 ≥ 0.15.
5. Synthetic feasibility: SMILES ≤ 120 chars, no exotic atoms, ≤ 3 ring systems, ≤ 2 heteroatoms per ring; at least one simple 1–3 step route rationale.
6. Diversity: ≥ 8 distinct scaffold families among Top-10.

## Non-goals
No experimental assays; no retrosynthetic planning beyond rationale; no synthesis execution.
