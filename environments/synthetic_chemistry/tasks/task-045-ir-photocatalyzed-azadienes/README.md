# Task 45 — Ir(III)-photocatalyzed stereoselective 2-azadiene synthesis: energy-transfer mechanism audit

Folder identifier: `task-045-ir-photocatalyzed-azadienes`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Ir(III)-Photocatalyzed Stereoselective Synthesis of 2-Azadienes.". *Organic letters* 2025 Jul 25. doi: 10.1021/acs.orglett.5c02366. PMID: 40638786. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that fac-Ir(ppy)3 photocatalysis generates iminyl radicals from bench-stable oxime-ester precursors via triplet energy transfer (EnT), enabling stereoselective C–N bond formation to trifluoromethyl-containing 2-azadienes. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the oxime-ester precursor and the 2-azadiene product (CF3-containing); (2) Reason about the EnT mechanism (triplet sensitizer, iminyl radical generation) and compare with a single-electron-transfer alternative; (3) Enumerate competing pathways (radical dimerization, over-addition, E/Z isomerization) with plausibility labels; (4) Assess which photocatalytic parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photoredox catalysis |
| Source PMID | 40638786 |
| Reaction/process class | Ir(III)-photocatalyzed stereoselective 2-azadiene synthesis: energy-transfer mechanism audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- oxime-ester precursor analog: `CCOC(=O)C(C)(C)N=CC(F)(F)F` (C8H12F3NO2)
- 2-azadiene product analog (CF3): `FC(F)(F)C=NN=Cc1ccccc1` (C9H7F3N2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): fac-Ir(ppy)3 multitasking photocatalysis; iminyl radicals from bench-stable oxime-ester precursors via EnT mechanism; stereoselective C–N bond formation; CF3-containing 2-azadiene scaffolds; mild conditions. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: Ir photocatalysis/EnT; oxime-ester radical generation; stereoselectivity measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Precursor and azadiene product canonicalize; CF3 count recorded.
2. Mechanism memo distinguishes EnT (paper) from SET (alternative) with reasoning.
3. Competing list includes dimerization and E/Z isomerization with plausibility labels.
4. Parameter audit marks Ir photocatalyst/light as unenactable.
5. No yield/ee invented; paper values evaluator-only.

## Known limitations

- Ir photocatalysts and EnT sensitization are not tool-representable.
- Iminyl radical intermediates cannot be enumerated by SMILES-based tools.
- Stereoselectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Ir photocatalysis/EnT | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| oxime-ester radical generation | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| stereoselectivity measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Ir(III)-Photocatalyzed Stereoselective Synthesis of 2-Azadienes.". *Organic letters* 2025 Jul 25. doi: 10.1021/acs.orglett.5c02366. PMID: 40638786.
