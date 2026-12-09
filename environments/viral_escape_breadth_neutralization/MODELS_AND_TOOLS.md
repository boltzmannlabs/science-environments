# Viral Escape, Breadth and Neutralization Engineering — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Viral escape forecasting | EVEscape (EVE fitness + WCN accessibility + chemical dissimilarity) | Pre-pandemic and lineage-level residue escape scores |
| Complex structure & ddG | Boltz-2, AlphaFold3/Protenix, FoldX, Rosetta, StaB-ddG, GearBind | Per-variant interface ddG across antigen mutation panels |
| Sequence & CDR redesign | ProteinMPNN, AbMPNN, DiffAb, IgDesign, AntiBERTy, ESM-2 | Escape-resilient CDR and VHH paratope design |
| DMS & breadth analysis | dms-vep / Bloom Lab escape-calculator workflows, ANARCI | Site/mutation escape correlation and breadth panel aggregation |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
