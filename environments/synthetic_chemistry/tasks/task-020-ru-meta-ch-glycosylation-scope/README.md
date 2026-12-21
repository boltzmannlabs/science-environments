# Task 20 — Photoinduced Ru-catalyzed meta-C–H glycosylation: regiochemical-scope reasoning

Folder identifier: `task-020-ru-meta-ch-glycosylation-scope`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Photoinduced Ruthenium-Catalyzed meta-C-H Glycosylation.". *ACS catalysis* 2025 Jun 20. doi: 10.1021/acscatal.5c02183. PMID: 40568216. PMCID: PMC12186293. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that photoinduced Ru catalysis enables meta-selective C–H arylation of heteroarenes with glycosides under mild conditions, avoiding expensive phosphine ligands and delivering meta-C-aryl glycoside scaffolds relevant to SGLT2 inhibitors. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the heteroarene substrate and glycosyl coupling partner (acetobromoglucose analog); (2) Reason about the meta-vs-para/or regiochemical outcome and compare against the paper's selectivity claims; (3) Enumerate competing reaction classes (para-C–H arylation, homocoupling, glycoside hydrolysis) as plausible side outcomes; (4) Assess whether available planning tools can represent a glycosylation C–C coupling and record any representational gaps. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | C–H functionalization |
| Source PMID | 40568216 |
| Reaction/process class | Photoinduced Ru-catalyzed meta-C–H glycosylation: regiochemical-scope reasoning |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- acetobromoglucose: `CC(=O)OC[C@H]1O[C@H](Br)[C@H](OC(C)=O)[C@@H](OC(C)=O)[C@H](OC(C)=O)[C@@H]1OC(C)=O` (C17H23BrO11)
- anisole (arene substrate model): `COc1ccccc1` (C7H8O)
- methoxybenzene glycoside target model: `COc1cccc(COC2OC(COC(C)=O)C(O)C(OC(C)=O)C2OC(C)=O)c1` (C20H26O10)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): heteroarene 0.1 mmol, [RuCl2(p-cymene)]2 5.0 mol% (3.1 mg), glycoside 2.0 equiv (0.2 mmol), NaOAc 2.0 equiv (16.4 mg), 1,4-dioxane 1.0 mL, glovebox assembly, Parafluor (PARAFLOoding) photoinduced protocol; motivation includes canagliflozin/dapagliflozin meta-C-aryl glycoside scaffolds and expensive phosphine ligand alternatives (e.g. P(4-CF3-C6H4)3 at 51 EUR/mmol). Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: Ru photocatalysis/light-source chemistry; glovebox handling; glycoside stereocontrol assays. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Glycosyl bromide and substrate canonicalize; stereochemistry (alpha-bromide) preserved in the recorded SMILES.
2. Regiochemical memo explicitly compares meta vs ortho/para and cites directing-effect reasoning.
3. Side-reaction list includes >=2 distinct classes with mechanistic labels.
4. Representational gaps (Ru photocatalyst, light source) explicitly disclosed.
5. No yield claims; paper numbers evaluator-only.

## Known limitations

- Photoinduced Ru catalysis and light sources cannot be enacted or represented by the toolset.
- Glycoside stereochemistry is partially outside canonical-SMILES expressivity for planning tools.
- meta-Selectivity rationale depends on catalyst-substrate interaction data not available to tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Ru photocatalysis/light-source chemistry | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| glovebox handling | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| glycoside stereocontrol assays | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Photoinduced Ruthenium-Catalyzed meta-C-H Glycosylation.". *ACS catalysis* 2025 Jun 20. doi: 10.1021/acscatal.5c02183. PMID: 40568216. PMCID: PMC12186293.
