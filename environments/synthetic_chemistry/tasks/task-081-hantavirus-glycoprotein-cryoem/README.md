# Task 81 — In situ cryo-EM structures of hantavirus glycoprotein tetramers: assembly-mechanism audit

Folder identifier: `task-081-hantavirus-glycoprotein-cryoem`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"High-resolution in situ structures of hantavirus glycoprotein tetramers.". *Cell* 2026 Apr 30. doi: 10.1016/j.cell.2026.01.030. PMID: 41763200. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that high-resolution in situ cryo-EM of hantavirus glycoprotein tetramers via virus-like particle (VLP) systems reveals the lattice organization governing viral assembly and entry, resolving limitations of prior lower-resolution structural studies. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the hantavirus glycoprotein structural organization (tetramer, lattice) and VLP-based cryo-EM approach; (2) Reason about how in situ cryo-EM overcomes prior resolution limitations for glycoprotein lattices; (3) Enumerate structural-biology liabilities (glycoprotein flexibility, lattice heterogeneity, VLP formation) with plausibility labels; (4) Assess which cryo-EM parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Cryo-EM / structural virology |
| Source PMID | 41763200 |
| Reaction/process class | In situ cryo-EM structures of hantavirus glycoprotein tetramers: assembly-mechanism audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- glycoprotein peptide fragment: `NCC(=O)NCC(=O)O` (C4H8N2O3)
- lipid fragment: `CC(O)COP(=O)(O)OCC(C)(C)C` (C8H19O5P)
- VLP membrane analog: `COP(=O)(OCC(C)C)OCC(C)(C)C` (C10H23O4P)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): high-resolution in situ hantavirus glycoprotein tetramer structures (Cell 2026); VLP system; lattice organization; viral assembly and entry mechanisms. Specific resolution data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: cryo-EM data collection; VLP formation; image reconstruction. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Structural organization covers tetramer and lattice with VLP approach.
2. Reasoning explains in situ cryo-EM advantage over prior studies.
3. Liability list includes glycoprotein flexibility with plausibility label.
4. Parameter audit marks EM data collection as unenactable.
5. No resolution number invented; paper values evaluator-only.

## Known limitations

- Cryo-EM data collection and reconstruction are outside the toolset.
- Viral glycoprotein lattices are not SMILES-representable.
- Resolution prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| cryo-EM data collection | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| VLP formation | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| image reconstruction | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"High-resolution in situ structures of hantavirus glycoprotein tetramers.". *Cell* 2026 Apr 30. doi: 10.1016/j.cell.2026.01.030. PMID: 41763200.
