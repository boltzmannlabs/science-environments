# Task 30 — Copper-catalyzed sulfonylation of alkenes with CH3SSO3Na: deuterium-labeling and scope audit

Folder identifier: `task-030-cu-sulfonylation-alkenes`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Copper-catalyzed sulfonylation of alkenes with CH(3)SSO(3)Na.". *BMC chemistry* 2025 Feb 22. doi: 10.1186/s13065-025-01426-0. PMID: 39987151. PMCID: PMC11847399. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that Cu-catalyzed sulfonylation of alkenes with methanesulfonyl sodium salt (including CD3-labeled variant) proceeds via radical addition/elimination with regioselectivity controlled by alkene substitution. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of alpha-methyl styrene substrates and the sulfonylation product; (2) Reason about the role of hypervalent iodine(III) oxidant and Cu catalyst in the radical pathway; (3) Enumerate the deuterium-labeling strategy (CD3SSO3Na) and its analytical purpose (mechanistic tracing); (4) Assess which radical/oxidant parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Radical/photoredox sulfonylation |
| Source PMID | 39987151 |
| Reaction/process class | Copper-catalyzed sulfonylation of alkenes with CH3SSO3Na: deuterium-labeling and scope audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- alpha-methyl styrene: `C=C(C)c1ccccc1` (C9H10)
- sulfonylation product (methylsulfonyl adduct): `CC(CS(C)(=O)=O)(c1ccccc1)c1ccccc1` (C16H18O2S)
- methanesulfonyl sodium (CD3 analog): `[2H]c1ccccc1[S](=O)(=O)[Na]` (C6H5NaO2S)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): alpha-methyl styrenes 0.2 mmol, Cu(NO3)2 0.02 mmol, hypervalent iodine(III) 0.4 mmol, CD3SSO3Na 0.4 mmol, DMA 2.0 mL, Schlenk tube; trideuteromethyl variant for mechanistic tracing. Exact yields held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: Cu/hypervalent iodine radical chemistry; deuterium-labeling protocol; radical mechanism probing. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Alpha-methyl styrene and product canonicalize; deuterated analog handled explicitly.
2. Pathway memo names radical addition and beta-scission steps.
3. Deuterium rationale links CD3 label to mechanistic tracing (not synthetic utility).
4. Parameter audit marks Cu/hypervalent iodine/light as unenactable.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Cu catalyst, hypervalent iodine oxidant and DMA solvent are not tool-representable.
- Deuterium-labeled reagents (CD3SSO3Na) have non-standard SMILES; canonical form must be documented.
- Radical mechanism cannot be probed with SMILES-based tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| Cu/hypervalent iodine radical chemistry | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| deuterium-labeling protocol | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| radical mechanism probing | ORCA / xtb (free quantum chemistry); RDKit + OpenMM (free molecular mechanics) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Copper-catalyzed sulfonylation of alkenes with CH(3)SSO(3)Na.". *BMC chemistry* 2025 Feb 22. doi: 10.1186/s13065-025-01426-0. PMID: 39987151. PMCID: PMC11847399.
