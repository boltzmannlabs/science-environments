# Task 49 — Visible-light three-component Minisci-type reaction of 4-cyanopyridines: C2-selectivity reasoning

Folder identifier: `task-049-minisci-cyanopyridine-3component`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Visible-Light-Mediated Three-Component Minisci-Type Reaction of 4-Cyanopyridines.". *Organic letters* 2025 Sep 26. doi: 10.1021/acs.orglett.5c03473. PMID: 40944919. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a metal-free photocatalytic three-component Minisci-type reaction simultaneously installs amide and cyanopyridine functionalities into alkenes with rare C2-selective functionalization of 4-cyanopyridines, complementary to ipso substitution at C4. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of 4-cyanopyridine, the alkene partner and the three-component product; (2) Reason about C2-vs-C4 selectivity and compare with the paper's regiochemical claim; (3) Enumerate competing pathways (ipso substitution, homocoupling, defunctionalization) with plausibility labels; (4) Assess which photocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photoredox / Minisci chemistry |
| Source PMID | 40944919 |
| Reaction/process class | Visible-light three-component Minisci-type reaction of 4-cyanopyridines: C2-selectivity reasoning |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 4-cyanopyridine: `N#Cc1ccncc1` (C6H4N2)
- acrylamide (alkene partner): `C=CC(N)=O` (C3H5NO)
- three-component product analog: `CC(=O)n1ccc(C#N)c1` (C7H6N2O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): metal-free photocatalytic three-component Minisci-type reaction of 4-cyanopyridines (Org. Lett. 2025); simultaneous amide + cyanopyridine installation; rare C2-selectivity complementary to ipso C4 substitution; mild conditions; nitrile retention. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: photocatalytic Minisci reaction; radical three-component sequencing; regioselectivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. 4-Cyanopyridine, alkene and product canonicalize; nitrile retained in product.
2. Selectivity memo addresses C2 vs C4 (ipso) with reasoning.
3. Competing list includes ipso substitution with plausibility label.
4. Parameter audit marks photocatalyst/light as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Photocatalyst and light source are not tool-representable.
- Three-component radical sequences cannot be enumerated by SMILES-based tools.
- C2-selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photocatalytic Minisci reaction | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| radical three-component sequencing | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| regioselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Visible-Light-Mediated Three-Component Minisci-Type Reaction of 4-Cyanopyridines.". *Organic letters* 2025 Sep 26. doi: 10.1021/acs.orglett.5c03473. PMID: 40944919.
