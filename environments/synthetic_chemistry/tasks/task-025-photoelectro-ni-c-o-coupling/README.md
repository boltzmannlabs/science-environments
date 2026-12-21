# Task 25 — Photoelectrochemistry-promoted Ni-catalyzed C–O cross-coupling: condition-space and mechanism audit

Folder identifier: `task-025-photoelectro-ni-c-o-coupling`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Photoelectrochemistry-Promoted Ni-Catalyzed C-O Cross-Couplings.". *Precision chemistry* 2025 Jul 28. doi: 10.1021/prechem.5c00015. PMID: 40746585. PMCID: PMC12308595. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that photoelectrochemical oxidation regenerating Ni(I) enables Ni-catalyzed C–O cross-coupling (alkyl aryl ethers) more efficiently than traditional electrolysis. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the aryl halide, alcohol/phenol coupling partner and alkyl aryl ether product; (2) Compare the paper's optimized condition space (10 mol% NiCl2.glyme, 15 mol% dtbbpy, KCl/KBF4, quinuclidine, DMSO, 3.0 mA, 400–405 nm) with tool-recommended conditions; (3) Enumerate the role of each additive class (base, supporting electrolyte, mediator) as mechanistic hypotheses, labeled accordingly; (4) Assess which electro/photochemical parameters are representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Photoelectrochemistry |
| Source PMID | 40746585 |
| Reaction/process class | Photoelectrochemistry-promoted Ni-catalyzed C–O cross-coupling: condition-space and mechanism audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- iodobenzene: `Ic1ccccc1` (C6H5I)
- phenol: `Oc1ccccc1` (C6H6O)
- diphenyl ether: `c1ccc(Oc2ccccc2)cc1` (C12H10O)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): optimized conditions 10 mol% NiCl2·glyme, 15 mol% dtbbpy, 1 equiv KCl + 1 equiv KBF4, 3 equiv quinuclidine, DMSO, constant-current 3.0 mA, 400–405 nm LED irradiation; substrate 1 0.9 mmol, 2 0.3 mmol; preliminary mechanistic studies propose Ni(I) regeneration vs traditional electrolysis. Optimization tables held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)
- Boltzmann `condition_recommendation` (reactants + validated product)

Not executable with available tools: photoelectrochemical cells; current/wavelength control; Ni(I) mechanistic probes. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Run `condition_recommendation` per the tool note above; record job identifiers and outputs verbatim.
6. Freeze all tool outputs with provenance BEFORE any literature comparison.
7. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
8. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Model pair and product canonicalize; diphenyl ether identity exact.
2. Condition comparison lists every paper parameter the toolset cannot express (current, light, electrolytes).
3. Additive-role table marks each role as hypothesis with mechanistic reasoning.
4. Mechanism (Ni(I) regeneration) labeled as paper-reported hypothesis, not tool output.
5. No yield invented; paper values evaluator-only.

## Known limitations

- Current density, LED wavelength and electrolyte identity are not tool-representable.
- Ni(I) regeneration mechanism is paper-reported; tools cannot probe it.
- Aliphatic alcohol C–O coupling substrates are underrepresented in forward-prediction data.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| photoelectrochemical cells | ChEMBL / PubChem BioAssay / BindingDB (activity data); BRENDA (enzyme kinetics); PDB / AlphaFold DB (structures); RNAcentral (RNA sequences); DWSIM (open-source process simulator); OpenFOAM (open CFD); pyDOE3 (open DoE); published reactor designs/electrochemical profiles in paper SI |
| current/wavelength control | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| Ni(I) mechanistic probes | ORCA / xtb (free quantum chemistry); RDKit + OpenMM (free molecular mechanics) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Photoelectrochemistry-Promoted Ni-Catalyzed C-O Cross-Couplings.". *Precision chemistry* 2025 Jul 28. doi: 10.1021/prechem.5c00015. PMID: 40746585. PMCID: PMC12308595.
