# Task 37 — Orodispersible films by hot-melt extrusion vs solvent casting: property-trade-off audit

Folder identifier: `task-037-odf-hme-vs-casting`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Orodispersible films prepared by hot-melt extrusion versus solvent casting.". *International journal of pharmaceutics* 2025 Apr 30. doi: 10.1016/j.ijpharm.2025.125536. PMID: 40164416. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that hot-melt extrusion (HME) and solvent casting of orodispersible films (ODFs) with the same composition produce films meeting pharmaceutical standards but differing in physical, chemical and functional properties (e.g. residual solvent, crystallinity, disintegration). Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of the poorly soluble API model and film-forming polymer; (2) Compare HME and solvent casting on residual solvent, crystallinity and disintegration using the paper's property set; (3) Enumerate process-liability differences (thermal degradation in HME, residual solvent in casting) with plausibility labels; (4) Assess which process parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Formulation / orodispersible films |
| Source PMID | 40164416 |
| Reaction/process class | Orodispersible films by hot-melt extrusion vs solvent casting: property-trade-off audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- indomethacin (API model): `COc1ccc2c(c1)c(CC(=O)O)c(C)n2C(=O)c1ccc(Cl)cc1` (C19H16ClNO4)
- HPMC fragment (anhydroglucose unit): `CC1OC(O)C(C)OC1O` (C6H12O4)
- plasticizer (glycerol): `OCC(O)CO` (C3H8O3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): ODFs by HME vs solvent casting, same composition, poorly soluble API (Int. J. Pharm. 2025); both met disintegration/dissolution standards; differences in physical/chemical/functional properties noted. Specific property data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: HME execution; solvent casting; film property characterization. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. API and polymer/plasticizer analogs canonicalize.
2. Matrix compares HME vs casting on residual solvent, crystallinity, disintegration.
3. Liability list distinguishes thermal (HME) vs residual-solvent (casting) risks.
4. Parameter audit marks extrusion/casting as unenactable.
5. No property number invented; paper values evaluator-only.

## Known limitations

- HME and solvent-casting execution are outside the toolset.
- Crystallinity/residual-solvent prediction is not supported by tools.
- Polymer structures are complex; only fragment models are representable.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| HME execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| solvent casting | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| film property characterization | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design); Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Orodispersible films prepared by hot-melt extrusion versus solvent casting.". *International journal of pharmaceutics* 2025 Apr 30. doi: 10.1016/j.ijpharm.2025.125536. PMID: 40164416.
