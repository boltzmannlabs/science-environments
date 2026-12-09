# CAR-T and CAR-NK Extracellular Binder Design — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Structure & aggregation patches | ABodyBuilder2, Boltz-2, AlphaFold3, TAP/SAP hydrophobic & positive patch calculators | VH–VL interface packing, surface hydrophobic/cationic patches driving spontaneous clustering |
| Affinity & kinetics (ddG) | FoldX, Rosetta, StaB-ddG, GearBind, Boltz-2 | Rational affinity weakening (detuning) into target K_D window |
| Nanobody & scFv PLMs | NbBench-evaluated VHH PLMs, ESM-2, AntiBERTy, BioPhi / AbNatiV | VHH/scFv thermostability, solubility and humanness |
| Synapse & tandem geometry | Boltz-2 / AlphaFold3 multimer + membrane-plane geometry scripts | Epitope membrane distance, hinge length matching and tandem VHH steric clearance |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
