# Task 93 — Scalable total synthesis of saxitoxin: route-efficiency and scalability audit

Folder identifier: `task-093-saxitoxin-total-synthesis`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Scalable total synthesis of saxitoxin and related natural products.". *Nature* 2025 Oct. doi: 10.1038/s41586-025-09551-5. PMID: 40858250. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a scalable total synthesis of saxitoxin (STX), a potent voltage-gated sodium-channel neurotoxin with pharmaceutical potential, overcomes the historical scalability limitations of hundreds of prior syntheses. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the saxitoxin structural class (guanidinium-containing alkaloid, voltage-gated Na+ channel blocker) and synthetic challenge; (2) Trace the total-synthesis route logic (key steps, stereocenters, scalability features) and compare with prior syntheses; (3) Enumerate synthetic liabilities (stereocenter control, protecting-group strategy, scale-up purification) with plausibility labels; (4) Assess which total-synthesis parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Natural product total synthesis |
| Source PMID | 40858250 |
| Reaction/process class | Scalable total synthesis of saxitoxin: route-efficiency and scalability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- guanidine fragment: `N=C(N)N` (CH5N3)
- saxitoxin core fragment analog: `NC1=Nc2ncn3c1c(N)nc(N)c23` (C7H7N7)
- protecting group (Bn): `Cc1ccccc1` (C7H8)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): scalable total synthesis of saxitoxin (Nature 2025); voltage-gated sodium channel interaction; pharmaceutical potential; hundreds of prior syntheses; scalability. Specific yield/scale data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: total-synthesis execution; compound characterization; scale-up purification. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Structural class documented (alkaloid, NaC blocker); fragments canonicalized.
2. Route memo explains key steps and scalability features.
3. Liability list includes stereocenter control with plausibility label.
4. Parameter audit marks synthesis execution as unenactable.
5. No yield number invented; paper values evaluator-only.

## Known limitations

- Total-synthesis execution is outside the toolset.
- Complex alkaloid stereochemistry is not fully SMILES-representable.
- Synthetic-route scalability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| total-synthesis execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents); NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| compound characterization | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| scale-up purification | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Scalable total synthesis of saxitoxin and related natural products.". *Nature* 2025 Oct. doi: 10.1038/s41586-025-09551-5. PMID: 40858250.
