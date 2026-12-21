# Task 46 — Photocatalytic direct C3-amidation of 2H-indazole: site-selectivity and metal-free audit

Folder identifier: `task-046-indazole-c3-amidation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Photocatalytic Direct C3-Amidation of 2H-Indazole.". *The Journal of organic chemistry* 2025 Aug 8. doi: 10.1021/acs.joc.5c00674. PMID: 40705940. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that transition-metal-free photocatalytic C3-amidation of 2H-indazoles proceeds under mild conditions with site-selectivity for the privileged indazole scaffold. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of 2H-indazole (two tautomers), the amidation product and the amide partner; (2) Reason about C3-vs-C2/N1 site-selectivity and compare with the paper's selectivity claims; (3) Enumerate competing pathways (N1-amidation, C3/C2 mixtures, over-reaction) with plausibility labels; (4) Assess which photocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photocatalytic C–H functionalization |
| Source PMID | 40705940 |
| Reaction/process class | Photocatalytic direct C3-amidation of 2H-indazole: site-selectivity and metal-free audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 1H-indazole: `c1ccc2[nH]ncc2c1` (C7H6N2)
- 2H-indazole: `c1ccc2n[nH]cc2c1` (C7H6N2)
- C3-amidation product model: `O=C(Nc1ccccc1)c1n[nH]c2ccccc12` (C14H11N3O)
- aniline (amide partner model): `Nc1ccccc1` (C6H7N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): first transition-metal-free 3-amidation of 2H-indazoles (J. Org. Chem. 2025); direct C3-amidation under mild photocatalytic conditions; focused-library motivation. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: photocatalytic C-H amidation; tautomer-specific selectivity measurement; light-source control. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Both indazole tautomers and product canonicalize; tautomer distinction documented.
2. Selectivity memo addresses C3 vs C2/N1 with reasoning.
3. Competing list includes N1-amidation with plausibility label.
4. Parameter audit marks photocatalyst/light as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Photocatalyst and light source are not tool-representable.
- Indazole tautomerism complicates single-structure planning; both tautomers must be documented.
- Site-selectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photocatalytic C-H amidation | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| tautomer-specific selectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| light-source control | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Photocatalytic Direct C3-Amidation of 2H-Indazole.". *The Journal of organic chemistry* 2025 Aug 8. doi: 10.1021/acs.joc.5c00674. PMID: 40705940.
