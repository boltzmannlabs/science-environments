# Task 76 — [18F]F-PSMA probe: radiofluorination chemistry and clinical-translation audit

Folder identifier: `task-076-f18-psma-probe-chemistry`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"The [18F] F-PSMA Probe: Chemical Perspectives.". *Current medicinal chemistry* 2025. doi: 10.2174/0109298673333642250102080759. PMID: 39835550. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that the [18F]F-PSMA probe for prostate cancer imaging relies on fluorine-18 chemistry that parallels stable-fluorine chemistry, and that understanding the synthesis design (precursor, cofactor, labeling) determines clinical imaging performance. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the [18F]F-PSMA probe design elements (fluorination site, precursor, targeting PSMA ligand, linker); (2) Document the 18F production chemistry (cyclotron, 18O-enriched water, proton bombardment; 109.8 min half-life); (3) Reason about how radiofluorination strategy maps to imaging performance, comparing with the review's perspectives; (4) Assess which radiochemistry parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Radiochemistry / 18F-PET |
| Source PMID | 39835550 |
| Reaction/process class | [18F]F-PSMA probe: radiofluorination chemistry and clinical-translation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- fluoride ion: `[F-]` (F-)
- precursor fragment (aryl trimethylammonium): `C[N+](C)(C)c1ccccc1` (C9H14N+)
- PSMA ligand fragment (urea): `NC(N)=O` (CH4N2O)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): [18F]F-PSMA probe chemical perspectives (Curr. Med. Chem. 2025); 18F half-life 109.8 min; cyclotron production from 18O water; parallels to stable fluorine chemistry; prostate cancer imaging. Specific imaging data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: radiolabeling execution; PET imaging; radiochemistry automation. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=4 components with structural fragments.
2. Production chemistry documented (isotope, half-life, method).
3. Mapping memo links fluorination strategy to imaging performance.
4. Parameter audit marks radiochemistry execution as unenactable.
5. No imaging number invented; review values evaluator-only.

## Known limitations

- Radiochemistry execution and PET imaging are outside the toolset.
- Radioactive isotopes are not SMILES-representable.
- Imaging performance prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| radiolabeling execution | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| PET imaging | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| radiochemistry automation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"The [18F] F-PSMA Probe: Chemical Perspectives.". *Current medicinal chemistry* 2025. doi: 10.2174/0109298673333642250102080759. PMID: 39835550.
