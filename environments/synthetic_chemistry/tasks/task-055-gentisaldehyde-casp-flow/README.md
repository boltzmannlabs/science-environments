# Task 55 — CASP-guided retrosynthesis + automated flow synthesis of polysubstituted gentisaldehydes: route-audit

Folder identifier: `task-055-gentisaldehyde-casp-flow`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Machine Learning-Driven Automated Synthesis of Polysubstituted Gentisaldehydes.". *Angewandte Chemie (International ed. in English)* 2025 Dec 15. doi: 10.1002/anie.202515595. PMID: 41108614. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that computer-aided synthesis planning (CASP) can deduce non-redundant, step-efficient routes to polysubstituted gentisaldehydes (PGAs) via selective 6-endo cyclization of cyclobutenediones with propargyl diacetate, implementable in an automated flow system. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the gentisaldehyde core, the cyclobutenedione precursor class and the propargyl diacetate partner; (2) Reconstruct the CASP-derived route logic (ring-formation step, redundancy reduction) and compare with the paper's streamlined synthesis; (3) Enumerate flow-implementation constraints (6-endo selectivity, residence time, cyclization temperature) with plausibility labels; (4) Assess which CASP/flow parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Computer-aided synthesis planning / flow |
| Source PMID | 41108614 |
| Reaction/process class | CASP-guided retrosynthesis + automated flow synthesis of polysubstituted gentisaldehydes: route-audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- gentisaldehyde core model: `O=c1ccc2cc(O)c(O)cc2c(=O)o1` (C10H6O5)
- propargyl diacetate: `CC(=O)OC#CCCOC(C)=O` (C8H10O4)
- cyclobutenedione precursor analog: `CC1C(=O)C(=O)C1=O` (C5H4O3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): CASP-guided synthesis of polysubstituted gentisaldehydes (Angew. Chem. 2025); automated flow system; selective 6-endo cyclization of cyclobutenedione derivatives with propargyl diacetate; reduced step redundancy. Exact route/yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: CASP algorithm execution; automated flow synthesis; 6-endo cyclization control. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Gentisaldehyde core and precursors canonicalize; core formula recorded.
2. Route memo identifies the ring-formation step and explains redundancy reduction.
3. Constraint list covers 6-endo selectivity and residence time with plausibility labels.
4. Parameter audit marks CASP engine and flow system as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- CASP algorithms and automated flow hardware are outside the toolset.
- Cyclobutenedione ring strain and 6-endo selectivity are not predictable with current tools.
- Propargyl diacetate intermediates cannot be fully probed by SMILES-based planning.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| CASP algorithm execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| automated flow synthesis | DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI; protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| 6-endo cyclization control | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Machine Learning-Driven Automated Synthesis of Polysubstituted Gentisaldehydes.". *Angewandte Chemie (International ed. in English)* 2025 Dec 15. doi: 10.1002/anie.202515595. PMID: 41108614.
