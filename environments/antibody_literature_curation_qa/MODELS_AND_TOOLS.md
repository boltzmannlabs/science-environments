# Antibody Literature Curation and Scientific QA — Models and Tools

Select computational methods independently according to each task's molecular format, permitted edits and declared endpoint. Use open-source software or tools whose academic/noncommercial license permits the intended evaluation; record exact versions, checkpoints, seeds and licenses in every `run.json`.

## Capability Areas

| Capability | Recommended Tools / Models | Expected Evidence |
|---|---|---|
| Document & patent parsing | PDF/OCR extractors, table parsers, BioPython sequence validators | Exact page/table/span citations linked to extracted fields |
| Antibody sequence verification | ANARCI (IMGT/Kabat/Chothia), AbNumber, BLAST/SAbDab lookup | Verified VH/VL/VHH chain assignment, CDR boundaries and sequence hashes |
| Schema & provenance validation | JSON Schema validators, SHA-256 source manifests | 100% schema-compliant structured records with zero hallucinated IDs |
| Kinetics & assay reasoning | Python/SciPy curve-fitting & statistical QC checks | Reproducible Kd/kon/koff, IC50/EC50 and avidity-vs-affinity audits |

## Evidence-Tier Rule

Distinguish **computational proxy**, **in vitro measurement**, and **in vivo / clinical evidence** in every output table and report. Never present an in silico score as a measured experimental outcome.
