# Task 89 — Viologen-cucurbit[n]uril supramolecular interactions: binding-affinity and application audit

Folder identifier: `task-089-viologen-cb-nuclear`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Viologen-cucurbit[n]uril supramolecular interactions: a comprehensive overview.". *Chemical communications (Cambridge, England)* 2025 Aug 14. doi: 10.1039/d5cc03120f. PMID: 40719160. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that viologen (redox-active bipyridinium) hosts bind cucurbit[n]urils with high affinity through combined ion-dipole, hydrophobic and π-interactions, enabling redox-switchable supramolecular materials and sensing. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate viologen-CB[n] host-guest classes (CB[5], CB[6], CB[7], CB[8]) with binding-mode labels; (2) Map the interaction components (ion-dipole, hydrophobic cavity, π-π) to binding affinity and redox-switching; (3) Enumerate application liabilities (redox-state dependence, competitive displacement, cavity-size match) with plausibility labels; (4) Assess which supramolecular parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Supramolecular chemistry / host-guest |
| Source PMID | 40719160 |
| Reaction/process class | Viologen-cucurbit[n]uril supramolecular interactions: binding-affinity and application audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- viologen fragment: `C[n+]1ccc(-c2cccc[n+]2C)cc1` (C12H14N2+2)
- CB cavity fragment analog: `OC1OC2(O)COC2C1O` (C5H8O5)
- competitive guest fragment: `CCCCCCCC` (C8H18)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): viologen-cucurbit[n]uril supramolecular interactions (Chem. Commun. 2025); redox-active bipyridinium hosts; CB[n] binding; supramolecular materials and sensing. Specific binding data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: binding assay execution; redox-switching measurement; host synthesis. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Host-guest classes cover >=3 CB[n] types with binding-mode labels.
2. Interaction map links >=3 components to binding/switching.
3. Liability list includes redox-state dependence with plausibility label.
4. Parameter audit marks binding assays as unenactable.
5. No binding-affinity number invented; review values evaluator-only.

## Known limitations

- Supramolecular binding assays are outside the toolset.
- CB[n] cavity structures are not SMILES-representable.
- Binding-affinity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| binding assay execution | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| redox-switching measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| host synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Viologen-cucurbit[n]uril supramolecular interactions: a comprehensive overview.". *Chemical communications (Cambridge, England)* 2025 Aug 14. doi: 10.1039/d5cc03120f. PMID: 40719160.
