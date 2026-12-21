# Task 54 — Enantioselective nucleophilic aromatic tele-substitution on tropone: leaving-group-direction audit

Folder identifier: `task-054-tele-substitution-tropone`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"An Enantioselective Nucleophilic Aromatic tele-Substitution.". *Journal of the American Chemical Society* 2025 Oct 15. doi: 10.1021/jacs.5c14328. PMID: 41032247. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that an appropriately placed leaving group on a tropone scaffold enables aminocatalytic enantioselective nucleophilic aromatic tele-substitution with carbon nucleophiles under mild conditions, where previously only harsh conditions were known. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the tropone substrate, the leaving-group placement and the tele-substitution product; (2) Reason about the tele-substitution relay (leaving group -> remote substitution site) and compare with classical SNAr positioning; (3) Enumerate competing pathways (direct substitution, racemic background, catalyst deactivation) with plausibility labels; (4) Assess which aminocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Asymmetric aromatic substitution |
| Source PMID | 41032247 |
| Reaction/process class | Enantioselective nucleophilic aromatic tele-substitution on tropone: leaving-group-direction audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- tropone scaffold analog: `O=C1C=CC(=O)C=C1` (C6H4O2)
- carbon nucleophile analog (malonate): `CC(=O)CC(C)=O` (C5H8O2)
- leaving-group tropone analog: `CC1=CC(OS(=O)(=O)c2ccc(C)cc2)C(=O)C=C1` (C14H14O4S)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): first leaving-group-directed aminocatalytic enantioselective nucleophilic aromatic tele-substitution on tropone (JACS 2025); carbon nucleophiles under mild conditions; previously only harsh conditions. Exact ee/yield data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: aminocatalytic tele-substitution; enantioselectivity measurement; leaving-group screening. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Tropone substrate, nucleophile and product canonicalize; leaving-group position documented.
2. Relay memo explains the remote-substitution logic with reasoning.
3. Competing list includes direct substitution with plausibility label.
4. Parameter audit marks aminocatalysis as unenactable.
5. No ee invented; paper values evaluator-only.

## Known limitations

- Aminocatalysts and enantiocontrol are not tool-representable.
- Tele-substitution relay is not enumerable by SMILES-based planning tools.
- Enantioselectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| aminocatalytic tele-substitution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| enantioselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| leaving-group screening | ORCA (free DFT); xtb / GFN2-xTB (free semiempirical); Materials Project / OQMD / AFLOW (open DFT databases); pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"An Enantioselective Nucleophilic Aromatic tele-Substitution.". *Journal of the American Chemical Society* 2025 Oct 15. doi: 10.1021/jacs.5c14328. PMID: 41032247.
