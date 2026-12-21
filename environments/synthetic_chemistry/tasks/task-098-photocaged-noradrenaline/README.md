# Task 98 — Chemically stable photocaged noradrenaline: cage-photophysical and release audit

Folder identifier: `task-098-photocaged-noradrenaline`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"A Chemically Stable Photocaged Noradrenaline.". *ACS chemical neuroscience* 2025 Aug 6. doi: 10.1021/acschemneuro.5c00241. PMID: 40626729. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a chemically stable photocaged derivative of noradrenaline provides spatiotemporally precise optical control over endogenous receptor activation, with cage stability and photouncaging kinetics determining the stimulus-neuronal response relationship. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the photocage design elements (cage group, noradrenaline core, linker) with structure labels; (2) Map cage photophysical properties (stability, uncaging wavelength, quantum yield) to release precision; (3) Enumerate design liabilities (cage stability vs release trade-off, byproduct toxicity, tissue penetration) with plausibility labels; (4) Assess which photopharmacology parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photopharmacology / caged neurotransmitters |
| Source PMID | 40626729 |
| Reaction/process class | Chemically stable photocaged noradrenaline: cage-photophysical and release audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- noradrenaline fragment: `NCC(O)CO` (C3H9NO2)
- photocage fragment (nitrobenzoin): `O=C(O)c1ccccc1` (C7H6O2)
- receptor analog fragment: `Nc1ncnc2[nH]ccc12` (C6H6N4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): chemically stable photocaged noradrenaline (ACS Chem. Neurosci. 2025); photoactivatable neurotransmitter; spatiotemporal receptor control; optical stimulus-neuronal response assay. Specific photophysical data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: photocage synthesis; uncaging measurement; neuronal activity recording. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=3 components with structural fragments.
2. Photophysical map links >=2 cage properties to release precision.
3. Liability list includes stability-vs-release trade-off with plausibility label.
4. Parameter audit marks uncaging/neuronal assays as unenactable.
5. No photophysical number invented; paper values evaluator-only.

## Known limitations

- Photocaging synthesis and neuronal assays are outside the toolset.
- Uncaging kinetics are not predicted by current tools.
- Receptor-activation precision cannot be simulated.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photocage synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| uncaging measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| neuronal activity recording | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"A Chemically Stable Photocaged Noradrenaline.". *ACS chemical neuroscience* 2025 Aug 6. doi: 10.1021/acschemneuro.5c00241. PMID: 40626729.
