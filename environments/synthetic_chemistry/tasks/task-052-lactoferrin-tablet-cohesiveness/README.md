# Task 52 — Oral tablets with lactoferrin (cohesive biomacromolecule): compressibility-trade-off audit

Folder identifier: `task-052-lactoferrin-tablet-cohesiveness`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Oral Tablet Formulations with Lactoferrin, a Cohesive Biomacromolecule.". *Pharmaceutics* 2025 Sep 2. doi: 10.3390/pharmaceutics17091151. PMID: 41012489. PMCID: PMC12473581. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that lactoferrin's cohesive biomacromolecular nature challenges direct-compaction tableting, requiring excipient and process adjustments to achieve acceptable tablet strength and disintegration. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of a model excipient set and document lactoferrin as a non-small-molecule API (protein); (2) Reason about how cohesiveness affects compaction, tablet strength and disintegration, comparing with the paper's formulation findings; (3) Enumerate formulation liabilities (capping, lamination, long disintegration) with plausibility labels; (4) Assess which tableting parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Formulation / tabletability |
| Source PMID | 41012489 |
| Reaction/process class | Oral tablets with lactoferrin (cohesive biomacromolecule): compressibility-trade-off audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- lactose analog: `CC1OC(CO)C(O)C(O)(CO)O1` (C7H14O6)
- cellulose fragment (MCC unit): `OCC1OC(O)C(CO)OC1O` (C6H12O6)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): oral tablet formulations with lactoferrin, a cohesive biomacromolecule (Pharmaceutics 2025); direct-compaction challenges; excipient/process adjustments. Exact compaction data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: tablet compaction execution; protein formulation; compaction measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Excipient analogs canonicalize; lactoferrin explicitly documented as non-SMILES protein.
2. Memo links cohesiveness to compaction/strength/disintegration with reasoning.
3. Liability list includes capping/lamination with plausibility labels.
4. Parameter audit marks tableting execution as unenactable.
5. No compaction number invented; paper values evaluator-only.

## Known limitations

- Lactoferrin is a protein; it cannot be carried in SMILES-based tool inputs.
- Tableting execution and compaction measurement are outside the toolset.
- Cohesiveness prediction is not supported by current tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| tablet compaction execution | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design); protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| protein formulation | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |
| compaction measurement | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Oral Tablet Formulations with Lactoferrin, a Cohesive Biomacromolecule.". *Pharmaceutics* 2025 Sep 2. doi: 10.3390/pharmaceutics17091151. PMID: 41012489. PMCID: PMC12473581.
