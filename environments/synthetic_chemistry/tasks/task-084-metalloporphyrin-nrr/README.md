# Task 84 — Metalloporphyrin/phthalocyanine catalysts for electrocatalytic nitrogen fixation: MN4-site audit

Folder identifier: `task-084-metalloporphyrin-nrr`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Metalloporphyrin/Phthalocyanine Catalysts for Electrocatalytic Nitrogen Fixation.". *Advanced science (Weinheim, Baden-Wurttemberg, Germany)* 2025 Oct. doi: 10.1002/advs.202509323. PMID: 40936100. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that metalloporphyrin/phthalocyanine complexes with well-defined MN4 sites serve as excellent electrocatalytic models for nitrogen fixation due to structural tunability and chemical stability. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate MN4 catalyst classes (metal centers: Fe, Ru, Mo, Co; porphyrin vs phthalocyanine ligands) with structure labels; (2) Map metal-center and ligand design to N2 activation and ammonia selectivity with reasoning; (3) Reason about the NRR selectivity challenge (HER competition, NH3 quantification) and the review's assessment; (4) Assess which molecular-catalyst parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Nitrogen reduction / molecular catalysts |
| Source PMID | 40936100 |
| Reaction/process class | Metalloporphyrin/phthalocyanine catalysts for electrocatalytic nitrogen fixation: MN4-site audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- porphyrin fragment: `c1cc(-c2cc3nc(c2)-c2ccc(cc2)N3)c[nH]1` (C15H11N3)
- iron center: `[Fe]` (Fe)
- dinitrogen: `N#N` (N2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): metalloporphyrin/phthalocyanine MN4 catalysts for electrocatalytic nitrogen fixation (Adv. Sci. 2025); structural tunability; chemical stability; ORR/CO2RR/NRR applications. Specific yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: NRR testing; ammonia quantification; catalyst synthesis. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. MN4 classes cover >=3 metal centers with structure labels.
2. Design map links metal/ligand to N2 activation.
3. NRR memo explains HER competition and quantification issues.
4. Parameter audit marks NRR testing as unenactable.
5. No yield number invented; review values evaluator-only.

## Known limitations

- NRR testing is outside the toolset.
- MN4-site N2 activation is not tool-representable.
- Ammonia yield prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| NRR testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| ammonia quantification | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| catalyst synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Metalloporphyrin/Phthalocyanine Catalysts for Electrocatalytic Nitrogen Fixation.". *Advanced science (Weinheim, Baden-Wurttemberg, Germany)* 2025 Oct. doi: 10.1002/advs.202509323. PMID: 40936100.
