# Models and tools

Versions come from the original evidence documentation and the archived execution documentation.

| Model or tool | Version and source | License or access | Role and validation status |
| --- | --- | --- | --- |
| inkling | Execution model reported by the run owner. Checkpoint and request identifiers are unavailable. | Hosted model. The original account and access configuration are unrecorded. | Execution agent. No standalone model validation was recorded. |
| RDKit | 2025.03.6. [RDKit](https://www.rdkit.org/) | Open-source BSD license. | Chemical graphs, descriptors, ECFP4 similarity, conformers. Identity and output consistency checks. |
| Boltzmann global_ic50 | Hosted Boltzmann platform. Job ID 6b2240eae8c6aac9f117a78f. | Hosted Boltzmann platform. | Predicted pIC50 for 50 candidates. Validation: partial; "Protein semantics are not verified by the generic CSV parser" warning was approved best-effort. Target sequence verified against UniProt Q07820 (350 aa). |
| AutoDock Vina | Python bindings. | Open-source. | Docking into 2PQK (human Mcl-1 + Bim BH3, 2.00 Å, X-ray). 51 ligands docked successfully (50 candidates + MIM1). Scoring function: Vina SF; grid 0.375 Å; exhaustiveness 8. |
| Meeko | MoleculePreparation with gasteiger charges. | Open-source. | Ligand preparation for Vina. 2 receptor residues failed template matching; ignored with allow_bad_res=True. |
| Python | 3.12. | Python Software Foundation license. | Execution. |

Not installed anywhere on host: Gaussian (g09/g16), ORCA, PSI4, xtb, cclib, OpenBabel CLI, MACE, GROMACS. No experimental validation data is available.
