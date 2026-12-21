# Task 33 — Aerosolizable CBD nanosuspension: bottom-up design-parameter reasoning

Folder identifier: `task-033-cbd-aerosolizable-nanosuspension`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Design and Bottom-up Production of an Aerosolizable Cannabidiol Nanosuspension.". *Molecular pharmaceutics* 2025 Jan 6. doi: 10.1021/acs.molpharmaceut.4c01095. PMID: 39659113. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a bottom-up-designed CBD nanosuspension with controlled droplet size and aerosolization behavior improves pulmonary delivery versus the oral-solution benchmark (Epidiolex). Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of cannabidiol and the key excipients (stabilizer, solvent); (2) Reason about how antisolvent precipitation parameters (ratio, stirring, stabilizer) control droplet size, comparing with the paper's design; (3) Enumerate aerosolization-relevant quality attributes (MMAD, polydispersity, respirable fraction) with plausibility labels; (4) Assess which formulation parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Formulation / nanosuspension |
| Source PMID | 39659113 |
| Reaction/process class | Aerosolizable CBD nanosuspension: bottom-up design-parameter reasoning |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- cannabidiol: `C=C(C)[C@@H]1CCC(C)=C[C@H]1c1c(O)cc(CCCCC)cc1O` (C21H30O2)
- stabilizer analog (poloxamer fragment): `COCC(C)COCC(C)C` (C9H20O2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): bottom-up aerosolizable CBD nanosuspension designed; oral bioavailability challenge cited (Epidiolex oral solution); antisolvent precipitation with stabilizer control; aerosolization characterized. Specific size/MMAD data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: nanoprecipitation execution; aerosolization characterization; droplet-size measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. CBD and stabilizer analog canonicalize.
2. Memo links antisolvent parameters to droplet size with mechanistic reasoning.
3. Quality list includes MMAD and polydispersity with plausibility labels.
4. Parameter audit marks precipitation/aerosolization as unenactable.
5. No MMAD or size number invented; paper values evaluator-only.

## Known limitations

- Antisolvent precipitation and aerosolization testing are outside the toolset.
- Droplet-size and MMAD prediction is not supported by current tools.
- Excipient-polymer structures are complex; only analog models are representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| nanoprecipitation execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| aerosolization characterization | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design); Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| droplet-size measurement | source-paper SI data (free via journal/publisher); open QSAR/ML property tools (scikit-learn, RDKit descriptors) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Design and Bottom-up Production of an Aerosolizable Cannabidiol Nanosuspension.". *Molecular pharmaceutics* 2025 Jan 6. doi: 10.1021/acs.molpharmaceut.4c01095. PMID: 39659113.
