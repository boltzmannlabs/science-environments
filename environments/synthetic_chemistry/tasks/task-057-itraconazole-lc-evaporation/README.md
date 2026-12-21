# Task 57 — Solvent evaporation and frozen liquid-crystalline order in amorphous itraconazole: order-retention audit

Folder identifier: `task-057-itraconazole-lc-evaporation`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Effect of solvent evaporation on the liquid-crystalline order of itraconazole.". *Scientific reports* 2025 Nov 17. doi: 10.1038/s41598-025-23979-9. PMID: 41249286. PMCID: PMC12623910. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that solvent evaporation (dichloromethane) produces amorphous itraconazole with smectic liquid-crystalline order extending ~2x further (~30 nm) than melt-derived material, because the glass below ~330 K freezes the pre-existing LC order. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identity of itraconazole (triazole-containing antifungal, CID 55283) and its mesogenic substructure; (2) Reason about how evaporation pathway freezes nematic/smectic order into the glass, comparing with the paper's X-ray scattering evidence; (3) Enumerate amorphous-form liabilities (order loss on reheating, polymorphic ambiguity, batch variability) with plausibility labels; (4) Assess which solid-form characterization parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Amorphous solid dispersion / liquid crystals |
| Source PMID | 41249286 |
| Reaction/process class | Solvent evaporation and frozen liquid-crystalline order in amorphous itraconazole: order-retention audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- itraconazole: `CCCCC(=O)N(Cc1ccc(Cl)c(Cl)c1)C1=NN2C=CN=C(C)C2N1CC` (C20H25Cl2N5O)
- triazole mesogen fragment: `Cn1cncn1` (C3H5N3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): solvent evaporation effect on LC order of itraconazole (Sci. Rep. 2025); model thermotropic LC (nematic/smectic); DCM evaporation gives smectic order to ~30 nm (~2x melt-derived); glass below ~330 K freezes LC order; X-ray scattering evidence. Exact order lengths held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: X-ray scattering measurement; DSC/PXD analysis; amorphization execution. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Itraconazole canonicalizes; triazole ring identified as mesogenic element.
2. Memo explains glass-freezing of LC order with reasoning tied to the paper.
3. Liability list includes order loss and polymorphic ambiguity with plausibility labels.
4. Parameter audit marks X-ray scattering as unenactable.
5. No order-length number invented; paper values evaluator-only.

## Known limitations

- X-ray scattering and thermal analysis are outside the toolset.
- Liquid-crystalline order is not SMILES-representable.
- Order-retention prediction is not supported by current tools.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| X-ray scattering measurement | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra) |
| DSC/PXD analysis | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra) |
| amorphization execution | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Effect of solvent evaporation on the liquid-crystalline order of itraconazole.". *Scientific reports* 2025 Nov 17. doi: 10.1038/s41598-025-23979-9. PMID: 41249286. PMCID: PMC12623910.
