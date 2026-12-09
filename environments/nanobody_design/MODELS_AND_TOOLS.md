# Models and Tools

Nanobody workloads use the shared antibody/nanobody generator lineage (RFantibody fine-tuned RFdiffusion antibody design, BoltzGen) plus these task-relevant capabilities. Missing capabilities are implemented with open-source equivalents and executed; record actual methods and versions per run.

| Capability | Role | Notes |
|---|---|---|
| RFantibody / fine-tuned RFdiffusion (antibody lineage) | Epitope/hotspot-conditioned VHH backbone generation | Fine-tuned variant required; vanilla RFdiffusion is significantly worse for VHHs |
| ProteinMPNN | Backbone-conditioned CDR sequence design | Declared temperature and sequences-per-backbone budget |
| Boltz-2 / AlphaFold2-RoseTTAFold2 / ColabFold | Complex prediction and filtering | RF2 design-consistency Ca RMSD and pAE; AF3 Ca RMSD and ipTM filters per task |
| Rosetta (InterfaceAnalyzer) | Interface energy, burial, packing | Reference-complex energies for pass-rate criteria |
| OASis (Identity) | Humanness scoring | Relaxed peptide prevalence >=10% subjects; therapeutic-CDR and random-CDR control panels |
| Therapeutic Nanobody Profiler (TNP) | Nanobody developability descriptors | TAP principles adapted to VHHs; clinical-stage calibration set |
| SAP / CamSol / AGGRESCAN3D 2.0 / FR2-specific predictors | Aggregation and solubility | Keep general and FR2-specific score definitions separate |
| AB-Bind / PRODIGY-style ddG estimators | Interface ddG and affinity estimation | PRODIGY Kd estimates remain predictions, separate from measured values |
| HADDOCK + umbrella sampling (WHAM) | Docking and PMF references for tandem constructs | Source-era PMF/dG values kept as references |
| Verify3D / ERRAT / Ramachandran (MolProbity) | Model quality checks | Construct validation stage |
| Stability-Binding DDG | Stability/binding ddG for lead candidates | Registered method name "Stability-Binding DDG" |
| GROMACS | MD stability assessment | 20 ns equilibration precedents in source papers |
