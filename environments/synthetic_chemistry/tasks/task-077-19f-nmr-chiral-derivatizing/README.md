# Task 77 — Chloride-gated 19F NMR chiral differentiation of amines: derivatizing-reagent design audit

Folder identifier: `task-077-19f-nmr-chiral-derivatizing`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Chloride Anions Unlock 19F NMR Chiral Differentiation of Primary and Acyclic Secondary Amines.". *The Journal of organic chemistry* 2026 Dec 2. doi: 10.1021/acs.joc.6c01940. PMID: 43123650. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a 19F-labeled chiral derivatizing reagent bearing an isothiocyanate reactive group and trifluoromethyl reporter enables rapid chiral discrimination of primary and acyclic secondary amines by 19F NMR, with chloride anions unlocking the differentiation. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the derivatizing-reagent design elements (isothiocyanate group, CF3 reporter, alpha-stereogenic center); (2) Reason about how the alpha-carbon stereocenter translates the amine configuration into distinct 19F NMR signals; (3) Enumerate substrate-scope liabilities (primary vs acyclic secondary amines, cyclic amine limitation) with plausibility labels; (4) Assess which chiral-analysis parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | 19F NMR / chiral analysis |
| Source PMID | 43123650 |
| Reaction/process class | Chloride-gated 19F NMR chiral differentiation of amines: derivatizing-reagent design audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- isothiocyanate group: `N=C=S` (CHNS)
- trifluoromethyl reporter: `FC(F)F` (CHF3)
- primary amine substrate: `CCN` (C2H7N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): chloride-anion 19F NMR chiral differentiation (J. Org. Chem. 2026); isothiocyanate reactive group; CF3 reporter; alpha-carbon stereogenic center; primary and acyclic secondary amines. Specific spectral data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: NMR measurement; derivatization chemistry; chiral resolution. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Reagent elements cover all design components with structural fragments.
2. Differentiation memo explains stereocenter-to-signal translation.
3. Scope list includes primary vs secondary amine applicability.
4. Parameter audit marks NMR measurement as unenactable.
5. No spectral number invented; paper values evaluator-only.

## Known limitations

- NMR measurement and derivatization are outside the toolset.
- 19F chemical-shift differentiation is not predicted by current tools.
- Diastereomer chemical-shift differences cannot be computed reliably.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| NMR measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| derivatization chemistry | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| chiral resolution | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Chloride Anions Unlock 19F NMR Chiral Differentiation of Primary and Acyclic Secondary Amines.". *The Journal of organic chemistry* 2026 Dec 2. doi: 10.1021/acs.joc.6c01940. PMID: 43123650.
