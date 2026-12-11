# Task 100 — Superacid-resistant macrocyclic BODIPYs: boron-chelation stability audit

Folder identifier: `task-100-superacid-bodipy-calixpyrrole`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Superacid-resistant macrocyclic BODIPYs.". *Nature communications* 2026 Mar 19. doi: 10.1038/s41467-026-70499-9. PMID: 41856999. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that calix[3]pyrrole-based macrocyclic BODIPYs harness a synergistic boron-chelation effect to achieve exceptional acid stability, preventing the deboronation-driven fluorescence degradation of conventional BODIPY fluorophores. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the BODIPY structural class (dipyrromethene BF2 core) and its acid-degradation mechanism (deboronation); (2) Trace the calix[3]pyrrole macrocyclic design and boron-chelation stability mechanism; (3) Enumerate design liabilities (synthetic complexity, fluorescence quantum-yield trade-off, substituent effects) with plausibility labels; (4) Assess which fluorophore-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Fluorous/boron chemistry / fluorophores |
| Source PMID | 41856999 |
| Reaction/process class | Superacid-resistant macrocyclic BODIPYs: boron-chelation stability audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- dipyrromethene core fragment: `Cc1cc2cc[nH]c2[nH]1` (C7H8N2)
- calixpyrrole fragment analog: `Cc1c[nH]cc1-c1[nH]ccc1-c1ccc[nH]1` (C13H13N3)
- acid substrate: `O=S(=O)(O)O` (H2O4S)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): superacid-resistant macrocyclic BODIPYs (Nat. Commun. 2026); calix[3]pyrrole macrocycle; synergistic boron-chelation; acid-stable fluorescence. Specific photophysical data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: fluorophore synthesis; photophysical measurement; acid-stability testing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. BODIPY class and deboronation mechanism documented.
2. Stability memo explains boron-chelation effect.
3. Liability list includes quantum-yield trade-off with plausibility label.
4. Parameter audit marks photophysical measurement as unenactable.
5. No photophysical number invented; paper values evaluator-only.

## Known limitations

- Fluorophore synthesis and photophysical measurement are outside the toolset.
- BF2-core boron chelation is not fully SMILES-representable.
- Acid-stability prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| fluorophore synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| photophysical measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| acid-stability testing | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Superacid-resistant macrocyclic BODIPYs.". *Nature communications* 2026 Mar 19. doi: 10.1038/s41467-026-70499-9. PMID: 41856999.
