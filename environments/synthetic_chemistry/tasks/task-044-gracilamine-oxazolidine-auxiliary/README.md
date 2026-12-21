# Task 44 — Enantioselective (-)-gracilamine synthesis via tyrosine-derived oxazolidine: desymmetrization audit

Folder identifier: `task-044-gracilamine-oxazolidine-auxiliary`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Asymmetric Synthesis of Unnatural (-)-Gracilamine.". *Organic letters* 2025 Jul 11. doi: 10.1021/acs.orglett.5c02377. PMID: 40590237. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a tyrosine-derived oxazolidine serves as both protecting group and chiral auxiliary, guiding oxidative dearomatization and desymmetrization of a prochiral dienone to establish a quaternary carbon en route to (-)-gracilamine in 10 steps. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the tyrosine-derived starting material and the target alkaloid skeleton (gracilamine, no PubChem record — structure from the paper); (2) Trace the key stereo-control elements (oxazolidine auxiliary, oxidative dearomatization, quaternary-carbon desymmetrization) and label each as a hypothesis or a paper-demonstrated step; (3) Enumerate the protecting-group/auxiliary dual-role logic and compare it with a conventional TBS/Bn strategy; (4) Assess which asymmetric-synthesis design decisions are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Asymmetric total synthesis |
| Source PMID | 40590237 |
| Reaction/process class | Enantioselective (-)-gracilamine synthesis via tyrosine-derived oxazolidine: desymmetrization audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- N-nosyl-tyrosine methyl ester: `COC(=O)[C@@H](Cc1ccc([N+](=O)[O-])cc1)NS(=O)(=O)c1ccc([N+](=O)[O-])cc1` (C16H15N3O8S)
- oxazolidine auxiliary analog: `COc1cc2cn1COC(C)C(O)C2` (C10H15NO3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): (-)-gracilamine in 10 steps from N-nosyl-tyrosine methyl ester; tyrosine-derived oxazolidine as protecting group + chiral auxiliary; oxidative dearomatization establishes quaternary carbon; desymmetrization of prochiral dienone; cascade completion. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: oxidative dearomatization; desymmetrization execution; auxiliary stereocontrol. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Starting material canonicalizes; gracilamine skeleton drawn from the paper and flagged as paper-derived (no PubChem entry).
2. Trace covers all three key stereo-control elements with correct ordering.
3. Auxiliary comparison states at least one advantage and one limitation of the dual-role design.
4. Tool-amenability audit marks dearomatization/desymmetrization execution as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- (-)-Gracilamine has no PubChem record; its structure must come from the paper text, flagged as paper-derived.
- Oxidative dearomatization and desymmetrization are not enactable with the toolset.
- Auxiliary-controlled stereochemistry is not predictable with current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| oxidative dearomatization | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| desymmetrization execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| auxiliary stereocontrol | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Asymmetric Synthesis of Unnatural (-)-Gracilamine.". *Organic letters* 2025 Jul 11. doi: 10.1021/acs.orglett.5c02377. PMID: 40590237.
