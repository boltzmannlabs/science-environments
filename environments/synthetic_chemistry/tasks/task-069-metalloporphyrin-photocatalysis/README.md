# Task 69 — Metalloporphyrins in bio-inspired photocatalytic conversions: structure-function audit

Folder identifier: `task-069-metalloporphyrin-photocatalysis`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Metalloporphyrins in bio-inspired photocatalytic conversions.". *Chemical communications (Cambridge, England)* 2025 Mar 19. doi: 10.1039/d4cc06655c. PMID: 40009006. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that synthetic metalloporphyrins replicate natural porphyrin photocatalytic functions through tunable metal-center and peripheral substituent effects. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate metalloporphyrin classes (metal centers: Co, Fe, Mn, Ru; peripheral functionalization) with structure labels; (2) Map metal-center identity to photocatalytic function (CO2 reduction vs water oxidation) with mechanism labels; (3) Reason about bio-inspiration logic: which natural porphyrin functions are replicated and how; (4) Assess which photocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Bio-inspired photocatalysis |
| Source PMID | 40009006 |
| Reaction/process class | Metalloporphyrins in bio-inspired photocatalytic conversions: structure-function audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- porphyrin core analog: `c1cc(-c2cc3nc(c2)-c2ccc(cc2)N3)c[nH]1` (C15H11N3)
- cobalt center: `[Co]` (Co)
- iron center: `[Fe]` (Fe)
- CO2 substrate: `O=C=O` (CO2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): metalloporphyrins in bio-inspired photocatalytic conversions (Chem. Commun. 2025); photoredox/photophysical properties; CO2 reduction and water oxidation applications; metal-center tuning. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: photocatalytic testing; porphyrin synthesis; conversion measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Porphyrin classes cover >=4 metal centers with structure labels.
2. Metal-function map links >=2 metals to specific photocatalytic functions.
3. Bio-inspiration memo explains replication logic.
4. Parameter audit marks photocatalysis testing as unenactable.
5. No conversion number invented; review values evaluator-only.

## Known limitations

- Photocatalytic testing is outside the toolset.
- Metal-porphyrin coordination chemistry is not fully SMILES-representable.
- Conversion/selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photocatalytic testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| porphyrin synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| conversion measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Metalloporphyrins in bio-inspired photocatalytic conversions.". *Chemical communications (Cambridge, England)* 2025 Mar 19. doi: 10.1039/d4cc06655c. PMID: 40009006.
