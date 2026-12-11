# Task 109 — Porphyrin-azoheteroarene photoswitches: visible-light switching and photophysical audit

Folder identifier: `task-109-porphyrin-azoheteroarene-switch`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Porphyrin-azoheteroarenes: synthesis, photophysical, and computational studies.". *RSC advances* 2025 Aug 1. doi: 10.1039/d5ra03790e. PMID: 40861300. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that porphyrin-containing azoheteroarenes (Het-N=N-Ph with a porphyrin partner) undergo visible-light photoswitching with tunable thermal half-lives and photophysical properties, expanding the photoswitch library for photopharmacology beyond traditional azobenzenes. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the azoheteroarene design elements (heteroaryl ring identity, porphyrin conjugation, substitution) with structure labels; (2) Map heteroaryl identity to switching wavelength (visible-light operation), thermal stability and photophysical properties with reasoning; (3) Enumerate design liabilities (thermal back-isomerization, fatigue, porphyrin aggregation) with plausibility labels; (4) Assess which photoswitch-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photochromism / azoheteroarene photoswitches |
| Source PMID | 40861300 |
| Reaction/process class | Porphyrin-azoheteroarene photoswitches: visible-light switching and photophysical audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- azobenzene fragment: `c1ccc(/N=N/c2ccccc2)cc1` (C12H10N2)
- thienyl-azobenzene fragment: `c1ccc(/N=N/c2cccs2)cc1` (C10H8N2S)
- porphine fragment: `C1=Cc2cc3ccc(cc4ccc(cc5nc(cc1n2)C=C5)[nH]4)[nH]3` (C20H14N4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): porphyrin-azoheteroarene photoswitches (RSC Adv. 2025); Het-N=N-Ph azoheteroarenes; visible-light photoswitching for photopharmacology; synthesis, photophysical and computational studies. Specific photophysical data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: photoswitch synthesis; photophysical measurement; switching testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=3 components with structural fragments.
2. Switching map links heteroaryl identity to visible-light operation.
3. Liability list includes thermal back-isomerization with plausibility label.
4. Parameter audit marks photophysical measurement as unenactable.
5. No photophysical number invented; paper values evaluator-only.

## Known limitations

- Photoswitch synthesis and photophysical measurement are outside the toolset.
- Thermal half-life prediction is not supported by current tools.
- Porphyrin macrocycles are only fragment-representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photoswitch synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| photophysical measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| switching testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Porphyrin-azoheteroarenes: synthesis, photophysical, and computational studies.". *RSC advances* 2025 Aug 1. doi: 10.1039/d5ra03790e. PMID: 40861300.
