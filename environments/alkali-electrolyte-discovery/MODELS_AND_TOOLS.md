# Models and tools

Versions below come from the [original evidence manifest](artifacts/sha256-ece87d35f13236b3_python_20261213T204530Z_run-20261214-001_gpt-6.2-sol_deliverables-20261211.json) and the archived execution documentation. The inventory covers the reference run. Model validation and technical checks are reported at their recorded scope.

| Model or tool | Version and source | License or access | Role and validation status |
| --- | --- | --- | --- |
| GPT-6.2 Sol | Execution model reported by the run owner. Checkpoint and request identifiers are unavailable. | Hosted OpenAI model. The original account and access configuration are unrecorded. | Execution agent. No standalone model validation was recorded. |
| RDKit | 2025.03.6. [RDKit](https://www.rdkit.org/) | Open-source BSD license. | Chemical graphs, descriptors, conformers. Identity and output consistency checks. |
| PySCF | 2.13.0. [PySCF](https://pyscf.org/) | Open-source BSD license. | SCF/DFT/CCSD(T)/GW spot-check, SMD solvation, ion-complex binding. Frozen-core and T1 diagnostics null in QC results (disclosed). |
| scikit-learn | 1.8.0. [scikit-learn](https://scikit-learn.org/) | Open-source BSD license. | HistGradientBoostingRegressor + Ridge, random split holdout on pool A. Test MAE ΔHf 4.385 kcal/mol (R² 0.989), GW HOMO 0.141 eV (R² 0.868), GW LUMO 0.129 eV (R² 0.949). |
| NumPy / pandas | 2.4.4 / 2.3.3. [NumPy](https://numpy.org/), [pandas](https://pandas.pydata.org/) | Open-source BSD/ISC license. | Data processing. |
| ASE | Present. [ASE](https://ase-md.org/) | Open-source BSD license. | Geometry handling. |
| Python | 3.11.15. [Python](https://www.python.org/) | Python Software Foundation license. | Execution. |
| conda env `boltzmann-cg` | Linux 6.17.0-41-generic. | Public Anaconda channel. | Single toolchain for all science runs. |

Not installed anywhere on host (verified by full env sweep): Gaussian (g09/g16), ORCA, PSI4, xtb, cclib, OpenBabel CLI, MACE, GROMACS electrolyte stack. G4MP2 is therefore unavailable; the CCSD(T)/cc-pVDZ atomization-energy route is the documented substitute (deviation D1).
