# Task 29 — Comparative analysis of complanadine A total syntheses: route-efficiency and selectivity audit

Folder identifier: `task-029-complanadine-a-route-comparison`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Comparative analysis of complanadine A total syntheses.". *Beilstein journal of organic chemistry* 2025. doi: 10.3762/bjoc.21.178. PMID: 41189907. PMCID: PMC12581007. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that distinct total-synthesis strategies for complanadine A (Siegel, Mehta, etc.) differ in step economy, protecting-group strategy and stereocontrol, enabling comparative route assessment. This is a hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of complanadine A (C32H42N4, complex hexacyclic indole alkaloid); (2) Compare the major published total-synthesis routes (Siegel, Mehta, others) on step count, key bond-forming events and protecting-group strategy; (3) Enumerate the key stereochemical challenges (quaternary centers, bridgehead amines) and label which route addresses each; (4) Identify which route-planning questions are answerable with available tools versus requiring literature-level route comparison. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Total synthesis |
| Source PMID | 41189907 |
| Reaction/process class | Comparative analysis of complanadine A total syntheses: route-efficiency and selectivity audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- complanadine A: `C[C@@H]1C[C@H]2Cc3ncc(-c4ccc5c(n4)C[C@@H]4C[C@@H](C)C[C@]56NCCC[C@H]46)cc3[C@]3(C1)NCCC[C@H]23` (C32H42N4)
- indole core model: `c1ccc2c(c1)[nH]c1ccccc12` (C12H9N)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): Siegel's total synthesis completed via TMS removal (TBAF), hydrogenolytic benzyl removal, acidic formyl hydrolysis; Siegel route enabled first biological target determination (complanadine A as selective GPCR ligand); multiple routes compared (Mehta, others); Beilstein J. Org. Chem. 2025 comparative analysis. Exact step counts/yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: full multi-route literature comparison; protecting-group strategy design; stereochemical pathway modeling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Complanadine A canonicalizes; formula C32H42N4 recorded; complex ring system handled correctly.
2. Route comparison covers >=2 published strategies with step-count and key-event columns.
3. Stereochemical challenges include quaternary center and bridgehead amine; each mapped to a route.
4. Tool-amenability audit distinguishes retrosynthesis (partial) from full route comparison (literature-required).
5. No yield invented; paper route details evaluator-only.

## Known limitations

- Complex polycyclic alkaloids are poorly represented in retrosynthesis tools; route recovery is unreliable.
- Protecting-group strategy and stereocontrol are outside condition_recommendation's interface.
- Full multi-route comparison requires literature access the toolset does not provide.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| full multi-route literature comparison | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| protecting-group strategy design | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| stereochemical pathway modeling | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Comparative analysis of complanadine A total syntheses.". *Beilstein journal of organic chemistry* 2025. doi: 10.3762/bjoc.21.178. PMID: 41189907. PMCID: PMC12581007.
