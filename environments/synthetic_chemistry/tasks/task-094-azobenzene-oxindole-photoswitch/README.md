# Task 94 — Azobenzene-oxindole photochromic dyads: multi-geometry photophysical audit

Folder identifier: `task-094-azobenzene-oxindole-photoswitch`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Azobenzene-Oxindole Photochromic Dyads.". *Angewandte Chemie (International ed. in English)* 2025 May 26. doi: 10.1002/anie.202501872. PMID: 40126028. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that incorporating both azobenzene and oxindole photoresponsive units in a single dyad molecule enables multiple geometrical changes upon light stimulation, advancing photoswitchable materials and photopharmacology. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the dyad design elements (azobenzene switch, oxindole photoswitch, connection topology) with structure labels; (2) Map photoresponsive-unit identity to geometrical-change outcomes (E/Z isomerization, cyclization) with reasoning; (3) Enumerate photophysical liabilities (fatigue, wavelength selectivity, isomerization efficiency) with plausibility labels; (4) Assess which photoswitch parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photochromism / photoswitches |
| Source PMID | 40126028 |
| Reaction/process class | Azobenzene-oxindole photochromic dyads: multi-geometry photophysical audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- azobenzene fragment: `c1ccc(/N=N/c2ccccc2)cc1` (C12H10N2)
- oxindole fragment: `O=C1Cc2ccccc21` (C8H6O)
- linker fragment: `NCCc1ccccc1` (C8H11N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): azobenzene-oxindole photochromic dyads (Angew. Chem. 2025); multiple geometrical changes; photoresponsive units; supramolecular chemistry/photopharmacology applications. Specific photophysical data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: photophysical measurement; isomerization testing; fatigue testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=3 components with structural fragments.
2. Geometry map links >=2 units to geometrical outcomes.
3. Liability list includes photofatigue with plausibility label.
4. Parameter audit marks photophysical measurement as unenactable.
5. No photophysical number invented; paper values evaluator-only.

## Known limitations

- Photophysical measurement is outside the toolset.
- Photoswitch isomerization dynamics are not predicted by current tools.
- Multi-geometry switching cannot be simulated with available tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photophysical measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| isomerization testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| fatigue testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Azobenzene-Oxindole Photochromic Dyads.". *Angewandte Chemie (International ed. in English)* 2025 May 26. doi: 10.1002/anie.202501872. PMID: 40126028.
