# Antibody-Drug and Nanobody-Drug Conjugate Design — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Antibody/VHH structure & SASA | Boltz-2, AlphaFold3, IgFold, FreeSASA, MDTraj | Solvent accessibility, local electrostatic environment and steric clash around conjugation sites |
| Conjugation-site stability & pKa | FoldX, Rosetta, ThermoMPNN, PROPKA | Cys-mutation folding ddG, local thiol pKa and maleimide stability indicators |
| Linker-payload & hydrophobicity | RDKit (cLogP, TPSA, QED), SAP/PSH surface-patch calculators, OpenMM MD | Payload-induced hydrophobic surface patch expansion at DAR 2, 4 and 8 |
| ADC database & ML | ADCdb (NAR 2024), ESM-2 / antibody PLMs + molecular fingerprints | Therapeutic index, potency and clearance benchmarking across ADC records |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
