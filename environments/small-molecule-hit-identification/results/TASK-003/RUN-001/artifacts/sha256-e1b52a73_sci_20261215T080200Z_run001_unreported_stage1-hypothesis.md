# Stage 1 — Hypothesis

## Problem framing
Design a Top-10 shortlist of novel, synthetically tractable, CNS-penetrant, subtype-selective small-molecule antagonists of the human A2A adenosine receptor (hA2AAR, UniProt P29274) for a neurology indication. Reference structure: PDB 4EIY (hA2AAR/BRIL chimera, 1.8 Å, co-crystallized with ZM-241385).

## Structural/mechanistic hypotheses
1. A2AAR antagonists bind the orthosteric pocket (atypical GPCR, small extracellular cleft with a hydrogen-bonding triad anchored by TM3/TM5/TM6 residues). A pharmacophore featuring an H-bond donor/acceptor array (e.g., amine + amide/carbonyl) plus a lipophilic aromatic group and a polar C4 substituent mimics the ZM-241385 binding mode.
2. Subtype selectivity vs hA1AR (P30542), hA2BAR (P29275), hA3AR (P0DMS8): the pockets are highly homologous (~50-60% sequence identity overall, ~70%+ in transmembrane core), but differences concentrate in pocket-lining residues (e.g., extracellular loops and TM3/TM5 side chains). Selectivity must come from exploiting non-conserved pocket features and from shape complementarity, not just pharmacophore.
3. CNS penetration: hA2AAR is expressed in the CNS (striatum, etc.); candidates need logP ~1-3.5, TPSA < ~90-100 Å², MW < 450, low hERG / CYP liabilities, and BBB-favorable properties.

## Expected failure modes / risks
- Structure-based generation may return molecules that collapse onto the same scaffold or favor inactive shapes; mitigated by diversity screening (Tanimoto clustering) and scaffold counts.
- Vina-style docking scores are uncalibrated; mitigated by combining docking score + NESSO binding-affinity score (Boltzmann), ADMET prediction, novelty check, and an internal control (ZM-241385) for calibration.
- Selectivity claims based on sequence similarity / affinity prediction rather than measured affinities are weak; mitigated by reporting prediction-only selectivity with explicit caveats and by comparing against ZM-241385 and known antagonists as controls.
- Boltzmann worker failures are documented historically for some tools (e.g., Vina basic); mitigated by fallback paths and honest failure logging.

## Falsifiable success criteria
- Top-10 candidates: novelty — no Tanimoto ≥ 0.8 vs ZM-241385 or known published A2AAR ligands (ChEMBL similarity check); simple, synthetically tractable structures.
- On-target: docking pose (good score, interactions with key residues) + NESSO affinity prediction below ZM-241385 baseline or comparable.
- Selectivity: predicted affinity at hA2AAR weaker-but-differentiable vs hA1/hA2B/hA3 (and quantified selectivity ratios); at minimum, NESSO affinity at hA2A far below (better) than at subtype controls.
- CNS: BBB-positive prediction, TPSA/MW/logP/PSA within CNS guidelines, no obvious tox flags (AMES/DILI/hERG).
- Diversity: >= 4 distinct scaffold families in Top-10.
- Controls: ZM-241385 docked in 4EIY and scored; every candidate's metrics are reported relative to the control.
