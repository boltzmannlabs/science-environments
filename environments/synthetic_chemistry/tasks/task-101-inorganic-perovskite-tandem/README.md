# Task 101 — Durable all-inorganic perovskite tandem photovoltaics: cation-substitution stability audit

Folder identifier: `task-101-inorganic-perovskite-tandem`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Durable all-inorganic perovskite tandem photovoltaics.". *Nature* 2025 Jan. doi: 10.1038/s41586-024-08432-7. PMID: 39608398. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that substituting organic cations (methylammonium, formamidinium) with inorganic cations (Cs+) in perovskite tandem solar cells enhances long-term photostability and thermal stability, making all-inorganic tandem photovoltaics promising for durable deployment. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the perovskite cation-substitution concept (organic -> inorganic Cs+) and its stability rationale; (2) Trace the tandem-device design (bandgap combination, current matching, interface engineering) and compare with the paper's durability results; (3) Enumerate stability liabilities (phase segregation, ion migration, interface degradation) with plausibility labels; (4) Assess which perovskite-device parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Perovskite photovoltaics / tandems |
| Source PMID | 39608398 |
| Reaction/process class | Durable all-inorganic perovskite tandem photovoltaics: cation-substitution stability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- CsPbI3 fragment analog: `[Cs+]` (Cs+)
- transport layer fragment (Spiro analog): `C[N+](C)(C)C` (C4H12N+)
- electrode fragment (Au): `[Au]` (Au)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): durable all-inorganic perovskite tandem photovoltaics (Nature 2025); Cs+ substitution for organic cations; photostability and thermal stability; tandem device design. Specific efficiency data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: device fabrication; efficiency measurement; stability testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Cation-substitution concept documented with rationale.
2. Tandem memo explains bandgap/current-matching logic.
3. Liability list includes phase segregation with plausibility label.
4. Parameter audit marks device fabrication as unenactable.
5. No efficiency number invented; paper values evaluator-only.

## Known limitations

- Perovskite device fabrication and testing are outside the toolset.
- Perovskite crystal structures are not SMILES-representable.
- Device-stability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| device fabrication | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| efficiency measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| stability testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Durable all-inorganic perovskite tandem photovoltaics.". *Nature* 2025 Jan. doi: 10.1038/s41586-024-08432-7. PMID: 39608398.
