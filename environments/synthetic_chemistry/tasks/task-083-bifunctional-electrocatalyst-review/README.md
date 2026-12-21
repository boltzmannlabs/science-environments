# Task 83 — Bifunctional electrocatalysts for HER/OER: materials-design and stability audit

Folder identifier: `task-083-bifunctional-electrocatalyst-review`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Fundamentals and Perspectives on Materials for Bifunctional Electrocatalysis.". *Advanced science (Weinheim, Baden-Wurttemberg, Germany)* 2025 Oct. doi: 10.1002/advs.202509902. PMID: 40842088. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that bifunctional electrocatalysts catalyzing both the hydrogen evolution reaction (HER) and oxygen evolution reaction (OER) accelerate green hydrogen production, but that material design must balance activity, conductivity and long-term stability. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate bifunctional electrocatalyst classes (noble-metal alloys, transition-metal phosphides/sulfides, MOF-derived composites) with structure labels; (2) Map material-design levers (composition, morphology, support) to HER/OER activity and stability with reasoning; (3) Enumerate stability liabilities (dissolution, reconstruction, conductivity loss) with plausibility labels; (4) Assess which electrocatalyst-development parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Electrocatalysis / water splitting |
| Source PMID | 40842088 |
| Reaction/process class | Bifunctional electrocatalysts for HER/OER: materials-design and stability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- NiFe catalyst fragment: `[Fe+3].[Ni+2]` (FeNi+5)
- CoP catalyst fragment: `P.[Co]` (H3CoP)
- KOH electrolyte: `[K+].[OH-]` (HKO)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): bifunctional electrocatalysis for water splitting (Adv. Sci. 2025); HER and OER; green hydrogen production; material design strategies. Specific activity data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: electrolysis testing; catalyst synthesis; stability testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Catalyst classes cover >=3 types with structure labels.
2. Design map links >=3 levers to HER/OER performance.
3. Liability list includes dissolution with plausibility label.
4. Parameter audit marks electrolysis testing as unenactable.
5. No activity number invented; review values evaluator-only.

## Known limitations

- Electrolysis testing is outside the toolset.
- Bifunctional catalyst surfaces are not tool-representable.
- HER/OER overpotential prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| electrolysis testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| catalyst synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| stability testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Fundamentals and Perspectives on Materials for Bifunctional Electrocatalysis.". *Advanced science (Weinheim, Baden-Wurttemberg, Germany)* 2025 Oct. doi: 10.1002/advs.202509902. PMID: 40842088.
