# Stage 1 — Hypothesis: Dual SYK + HDAC6 Lead Optimization from Entospletinib

Date: 2026-12-16
Starting lead: Entospletinib (`C1COCCN1C2=CC=C(C=C2)NC3=NC(=CN4C3=NC=C4)C5=CC6=C(C=C5)C=NN6`), MW 411.5 Da, canonical SMILES `c1cn2cc(-c3ccc4cn[nH]c4c3)nc(Nc3ccc(N4CCOCC4)cc3)c2n1`, LogP ~3.85, TPSA ~83.4, 31 heavy atoms, 6 rings.

## Targets
- On-Target #1 — SYK kinase (UniProt P43405), PDB 4PUZ (SYK with GS-9973/Entospletinib-class inhibitor; ligand CG9, 31 atoms, resolved in the hinge/ATP-like pocket; pocket residues within 8 Å: Trp556, Ser557, Gly559, Val560, Phe558, Cys608, Trp609, Val555, Met605).
- On-Target #2 — HDAC6 catalytic domain 2 (UniProt Q9UBN7), PDB 5EDU (HDAC6-CD2 with Trichostatin A; ligand TSN, 44 atoms; pocket residues within 8 Å: Gly299, Ala298, Leu300, Ala296, Thr301, Gly295, Lys297, Ile269, Phe302, Leu268, Ala294, PHE358, Asp272, Leu303).

## Structural & mechanistic hypotheses

1. **SYK hinge binding preserved.** Entospletinib's pyrazole/pyrimidine hinge-binding core and the aniline NH that H-bonds to the hinge (Ser557 region) anchor the warhead. Modification should extend from the aniline phenyl (para position, meta position) or the pyridazine/pyrrole periphery rather than disrupt the hinge H-bond network. Retaining the 3-aminotetrahydropyrrole-aniline motif should preserve SYK potency; the aniline NH must remain H-bond donating.

2. **HDAC6 engagement via a second pharmacophore.** HDAC6 catalytic domain has the typical HDAC hydrophobic catalytic cleft (zinc-binding site) and a hydrophobic channel; HDAC6-specific surface features (e.g., the flexible C-terminal lobe, Ala294/Gly299 region) offer selectivity. A dual inhibitor must carry a second warhead (or modulated substituent) capable of occupying the HDAC hydrophobic channel. Because Entospletinib is a kinase hinge binder and is *not* an HDAC inhibitor by design, we hypothesize that extending from the aniline phenyl with a short hydrophobic/heteroaromatic tail toward the HDAC6 pocket can recruit HDAC6 engagement without destroying SYK affinity.

3. **Dual engagement geometry.** A direct conjugation of Entospletinib to a classic HDAC pharmacophore (e.g., hydroxamic acid, hydroxamate) risks losing SYK affinity and introducing hydrolytic instability (hydroxamic acid is a known PAINS-like liability in kinase design). More tractable: (a) a biaryl/amine linkage from the aniline NH or the pyridyl ring to a small HDAC-like pharmacophore, or (b) modest lipophilic/heteroaromatic expansion at the solvent-exposed SYK aniline phenyl to gain HDAC6 hydrophobic-channel affinity. Both are falsifiable.

4. **Selectivity hypothesis (HDAC6 vs Class I/IIa).** HDAC6 is a class IIa-like deacetylase but has a large, shallow hydrophobic pocket with distinct surface features vs HDAC1/2/3 (class I, deeper conserved pocket) and vs HDAC4/5/7 (class IIa, critically they share the zinc-binding mechanism but differ in loop structure). Modest hydrophobic substituents projected into the solvent-exposed region of the HDAC6 cleft are hypothesized to gain HDAC6 affinity while leaving class I HDACs (more constrained pockets) relatively untouched. We will score this via docking of all Top-10 candidates against 5EDU (HDAC6) as the primary on-target, and rank off-target selectivity (HDAC1/2/3, HDAC4/5/7) by structure-guided docking/QSPR proxies.

5. **Safety/ADMET risks.** Entospletinib is lipophilic (LogP ~3.85) with an aniline (PAINS risk from aniline-aniline / amine-aromatic pairs) and a polar pyridyl/pyrazole. Key risks: (a) aniline PAINS/reactive metabolites; (b) hERG (lipophilic, basic amine) — Entospletinib has a basic amine in the tetrahydropyrrole ring (pKa ~8-9); (c) metabolic soft spot on the pyrazole C-O bond; (d) low solubility. Mitigation: replace the amine-containing heterocycle with a less basic amine or cap it, add a solubilising carboxylate/het washy at the aniline meta position, or substitute the pyridazino-pyrazole core with a more metabolically stable ring.

6. **Synthetic feasibility.** Novel candidates must be synthetically tractable from the Entospletinib core: (a) aniline para-substitution via standard Suzuki/Sonogashira/acylation; (b) meta-aniline via Smiles rearrangement; (c) ring-expansion via C-H functionalisation on the thiophene/phenyl. Avoid hydroxamic acid warheads (hydrolytic instability, PAINS) unless a linker-ether route is used.

## Falsifiable success criteria

1. **SYK potency retained:** Top-10 candidates show vina-docking score ≤ Entospletinib's vina score at the same box, or ≥1 kcal/mol improvement, and visually/structurally retain hinge and pocket interactions.
2. **HDAC6 engagement plausible:** Top-10 candidates show vina-docking score ≤ Trichostatin-A reference score (or at least comparable to a positive-control HDAC6 pharmacophore) at the same box.
3. **Selectivity:** Top candidates show HDAC6 vina-score better than a simple naive off-target proxy; class I/IIa selectivity shown as a directional metric (docking-score gap vs HDAC1/2/3 and HDAC4/5/7 predictions).
4. **ADMET:** Top-10 all pass Lipinski (MW ≤ 500, LogP ≤ 5, HBD ≤ 5, HBA ≤ 10, TPSA ≤ 140 Å²), no known PAINS/reactive groups, predicted hERG/AMES/DILI low-risk via Boltzmann Property_Prediction.
5. **Novelty:** Tanimoto / scaffold-distinct from Entospletinib and from any published dual SYK-HDAC inhibitor; diversity across Top-10 (≥3 distinct modification classes).

## Out-of-scope / honest limits
- We are not running a full FEP+/MD-free-energy campaign; docking scores are estimates, not measured IC50/Ki.
- Off-target HDAC selectivity is assessed by docking/QSPR proxies, not by in-vitro panels.
- No wet-lab or ADMET-measurement is obtained.
