# Task 68 — Single-atom cocatalysts in photocatalysis: efficiency-factor audit

Folder identifier: `task-068-sa-cocatalyst-photocatalysis`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Single Atom Cocatalysts in Photocatalysis.". *Advanced materials (Deerfield Beach, Fla.)* 2025 Feb. doi: 10.1002/adma.202414889. PMID: 39969405. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that single-atom cocatalysts in photocatalysis differ fundamentally from single-atom catalysts in classic thermal catalysis due to the interplay of light absorption, charge separation and surface redox at the single-atom site. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate SAC-photocatalyst classes (metal SACs on semiconductors, coordination SACs, dual-atom sites) with structure labels; (2) Map the efficiency factors (charge separation, light absorption, atom utilization) to SAC design decisions; (3) Reason about the intrinsic differences from classic SAC catalysis as stated in the review; (4) Assess which photocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photocatalysis / single-atom catalysts |
| Source PMID | 39969405 |
| Reaction/process class | Single-atom cocatalysts in photocatalysis: efficiency-factor audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- titania support fragment: `[O]=[Ti]([OH])[OH]` (H2O3Ti)
- Pt-N4 single-atom site analog: `[Pt]` (Pt)
- sacrificial donor (TEOA): `CCN(CCO)CCO` (C6H15NO2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): single-atom cocatalysts in photocatalysis (Adv. Mater. 2025); intrinsic differences from classic SAC catalysis; efficiency factors; design principles. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: SAC synthesis; photocatalytic testing; charge-separation measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. SAC classes cover >=3 types with structure labels.
2. Efficiency map links >=3 factors to design decisions.
3. Difference memo explains SAC-vs-classic-SAC distinction.
4. Parameter audit marks photocatalysis testing as unenactable.
5. No efficiency number invented; review values evaluator-only.

## Known limitations

- Photocatalytic testing and SAC synthesis are outside the toolset.
- Single-atom sites are not SMILES-representable.
- Charge-separation efficiency prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| SAC synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| photocatalytic testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| charge-separation measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Single Atom Cocatalysts in Photocatalysis.". *Advanced materials (Deerfield Beach, Fla.)* 2025 Feb. doi: 10.1002/adma.202414889. PMID: 39969405.
