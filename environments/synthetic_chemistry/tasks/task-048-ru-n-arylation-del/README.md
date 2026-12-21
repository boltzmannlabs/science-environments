# Task 48 — Ruthenium-mediated N-arylation for DNA-encoded libraries: compatibility and scope audit

Folder identifier: `task-048-ru-n-arylation-del`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Ruthenium-Mediated N-Arylation for DNA-Encoded Libraries.". *Journal of the American Chemical Society* 2025 Sep 24. doi: 10.1021/jacs.5c11842. PMID: 40934888. PMCID: PMC12464987. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that Ru-mediated N-arylation conditions are compatible with the DNA-encoded library (DEL) workflow, enabling aryl-amine library synthesis that was previously difficult under Pd/Ru cross-coupling constraints. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the aryl halide partner, the amine-encoded fragment and the N-aryl product; (2) Audit DEL-compatibility constraints (DNA stability, aqueous buffer, temperature) against the paper's conditions; (3) Enumerate library-design liabilities (hydrolysis, dehalogenation, DNA damage) with plausibility labels; (4) Assess which DEL chemistry parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | DNA-encoded libraries |
| Source PMID | 40934888 |
| Reaction/process class | Ruthenium-mediated N-arylation for DNA-encoded libraries: compatibility and scope audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- 4-bromobenzylamine (amine fragment model): `NCCc1ccc(Br)cc1` (C8H10BrN)
- iodobenzene (aryl partner): `Ic1ccccc1` (C6H5I)
- N-aryl product model: `NCCc1ccc(-c2ccccc2)cc1` (C14H15N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): Ru-mediated N-arylation for DELs (JACS 2025); DEL-compatible conditions; aryl-amine library access. Exact compatibility/yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: DEL synthesis execution; DNA compatibility testing; Ru catalysis screening. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Aryl halide, amine fragment and product canonicalize.
2. Compatibility audit covers DNA stability, buffer and temperature constraints.
3. Liability list includes hydrolysis and DNA damage with plausibility labels.
4. Parameter audit marks DEL synthesis execution as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- DNA-encoded library synthesis is outside the toolset; DNA tags are not SMILES-representable.
- Ru catalysis conditions cannot be enacted or screened.
- DEL compatibility prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| DEL synthesis execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| DNA compatibility testing | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| Ru catalysis screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases); pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Ruthenium-Mediated N-Arylation for DNA-Encoded Libraries.". *Journal of the American Chemical Society* 2025 Sep 24. doi: 10.1021/jacs.5c11842. PMID: 40934888. PMCID: PMC12464987.
