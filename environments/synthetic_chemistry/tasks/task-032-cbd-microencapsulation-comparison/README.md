# Task 32 — Cannabidiol microencapsulation technique comparison: delivery-mechanism fit audit

Folder identifier: `task-032-cbd-microencapsulation-comparison`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Microencapsulation techniques for developing cannabidiol formulations: a review.". *Therapeutic delivery* 2025 Feb. doi: 10.1080/20415990.2024.2421155. PMID: 39529600. PMCID: PMC11849927. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (review) hypothesize that microencapsulation techniques (spray drying, coacervation, extrusion, nanoemulsion templating) differentially control CBD release, stability and bioavailability, with no single technique optimal across all indications. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of cannabidiol (C21H30O2, three stereocenters); (2) Compare microencapsulation techniques on encapsulation efficiency, release profile and scalability using the review's taxonomy; (3) Enumerate the stability liabilities of CBD (oxidation, isomerization, photodegradation) and map which technique addresses each; (4) Assess which formulation-design decisions are answerable with available tools versus requiring experimental formulation data. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Formulation / microencapsulation |
| Source PMID | 39529600 |
| Reaction/process class | Cannabidiol microencapsulation technique comparison: delivery-mechanism fit audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- cannabidiol: `C=C(C)[C@@H]1CCC(C)=C[C@H]1c1c(O)cc(CCCCC)cc1O` (C21H30O2)

## Literature reference data (evaluator-only; not shown to the agent)

Review facts (evaluator-only): microencapsulation techniques reviewed for CBD (Therapeutic Delivery 2025); spray drying, coacervation, extrusion and nanoemulsion templating compared on efficiency/release/stability; CBD stability liabilities (oxidation, isomerization) discussed. Specific efficiency numbers held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: microencapsulation execution; release-profile measurement; stability testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. CBD canonicalizes; C21H30O2 and stereochemistry recorded.
2. Comparison matrix covers >=3 techniques with release/stability/scalability columns.
3. Stability map links CBD liabilities to at least 2 mitigation techniques.
4. Tool-amenability audit marks formulation execution as unenactable.
5. No encapsulation-efficiency number invented; review values evaluator-only.

## Known limitations

- Formulation execution and release testing are outside the toolset.
- Review-based comparison cannot be validated against primary data here.
- CBD stereochemistry and isomerization are not captured by a single canonical SMILES.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| microencapsulation execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| release-profile measurement | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design) |
| stability testing | ICH stability guidelines Q1A-R1 (free, EMA/FDA); FDAIID/EMA guideline documents + published formulations in paper SI; pyDOE3 / pyDOE2 (open DoE design) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Microencapsulation techniques for developing cannabidiol formulations: a review.". *Therapeutic delivery* 2025 Feb. doi: 10.1080/20415990.2024.2421155. PMID: 39529600. PMCID: PMC11849927.
