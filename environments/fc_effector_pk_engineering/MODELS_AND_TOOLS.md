# Fc Effector, Isotype and PK Engineering — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Fc numbering & annotation | EU numbering (Kabat/IMGT constant-region mapping) | Exact EU residue maps for lower hinge (232–239), CH2 (240–340), CH3 (341–447) |
| Fc–receptor complex modeling | Boltz-2, AlphaFold3/Protenix, Rosetta InterfaceAnalyzer, FoldX | Fc–FcγR, Fc–FcRn (pH 6.0/7.4), Fc–C1q interface energies & ddG |
| pH / protonation modeling | PROPKA, OpenMM / constant-pH MD | His310/His435 protonation energetics governing pH-dependent FcRn binding |
| Deep mutational & generative Fc models | FcGPT-lineage PLMs, ESM-2, ProteinMPNN, ThermoMPNN | Multi-receptor profile scoring and CH2 thermostability ddG |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
