# Task 87 — Oriented titanium-MOF membrane for hydrogen purification: membrane-orientation audit

Folder identifier: `task-087-timof-membrane-h2-purification`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Oriented Titanium-MOF Membrane for Hydrogen Purification.". *Angewandte Chemie (International ed. in English)* 2025 Jan 2. doi: 10.1002/anie.202413701. PMID: 39318227. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that oriented titanium-MOF membranes achieve efficient hydrogen purification from purge gas (H2/N2) and coke gas (H2/CH4) through controlled membrane orientation, overcoming the low efficiency and high energy consumption of cryogenic distillation. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the hydrogen-purification baseline (cryogenic distillation of H2/N2 and H2/CH4) and its limitations; (2) Trace the oriented Ti-MOF membrane design (orientation control, pore selectivity, H2/impurity separation) and compare with the paper's results; (3) Enumerate membrane liabilities (orientation control, defect formation, H2 permeance-selectivity trade-off) with plausibility labels; (4) Assess which membrane-separation parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Gas separation / MOF membranes |
| Source PMID | 39318227 |
| Reaction/process class | Oriented titanium-MOF membrane for hydrogen purification: membrane-orientation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- Ti-MOF linker fragment: `O=C(O)c1ccc(C(=O)O)cc1` (C8H6O4)
- dihydrogen: `[H][H]` (H2)
- dinitrogen: `N#N` (N2)
- methane: `C` (CH4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): oriented titanium-MOF membrane hydrogen purification (Angew. Chem. 2025); H2/N2 purge gas and H2/CH4 coke gas; cryogenic distillation alternative; membrane orientation. Specific separation data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: MOF membrane fabrication; gas separation testing; orientation characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Baseline documented (cryogenic distillation, H2/N2 and H2/CH4).
2. Membrane memo explains oriented Ti-MOF design and separation logic.
3. Liability list includes orientation control with plausibility label.
4. Parameter audit marks membrane fabrication as unenactable.
5. No separation number invented; paper values evaluator-only.

## Known limitations

- MOF membrane fabrication and gas-separation testing are outside the toolset.
- MOF pore topology and orientation are not SMILES-representable.
- H2/impurity selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| MOF membrane fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| gas separation testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| orientation characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Oriented Titanium-MOF Membrane for Hydrogen Purification.". *Angewandte Chemie (International ed. in English)* 2025 Jan 2. doi: 10.1002/anie.202413701. PMID: 39318227.
