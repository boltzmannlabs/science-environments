# Task 21 — Atomically dispersed Pd on porous carbon for Suzuki–Miyaura: dispersion-versus-activity audit

Folder identifier: `task-021-atomic-dispersion-pd-suzuki`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Atomically Dispersed Palladium Promoted Suzuki-Miyaura Cross Coupling.". *ChemSusChem* 2025 Oct 23. doi: 10.1002/cssc.202500953. PMID: 40926748. PMCID: PMC12548944. Verified from PMC full text.

## Scientific problem and hypothesis

The authors hypothesize that atomically dispersed Pd on porous carbon (2.0 wt% Pd) exhibits maximum mole-specific activity for Suzuki–Miyaura biaryl formation at low temperature, with mononuclear Pd confirmed by EXAFS. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the coupling substrates and biphenyl product used in the activity benchmark; (2) Reason about how catalyst dispersion (mononuclear vs nanoparticle vs bulk) changes the expected activity profile, and compare with the paper's loading dependence; (3) Enumerate deactivation modes (leaching, aggregation, poisoning) as candidate explanations for activity loss, labeled by plausibility; (4) Determine which parts of the catalyst-structure question are answerable with available tools versus requiring EXAFS-level evidence. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Heterogeneous catalysis |
| Source PMID | 40926748 |
| Reaction/process class | Atomically dispersed Pd on porous carbon for Suzuki–Miyaura: dispersion-versus-activity audit |
| Reference basis | PMC full text |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- bromobenzene: `Brc1ccccc1` (C6H5Br)
- phenylboronic acid: `OB(O)c1ccccc1` (C6H7BO2)
- biphenyl: `c1ccc(-c2ccccc2)cc1` (C12H10)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): 2.0 wt% Pd/PCN showed the highest mole-specific activity; 5% Pd/Al2O3 and commercial 20% Pd/C inactive at 25 °C; EXAFS of 2.0 wt% Pd/PCN confirmed mononuclear Pd (absence of higher-shell backscattering). Exact biphenyl yields and TONs held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)
- Boltzmann `forward_reaction` (`target_mol` = dot-separated reactants)

Not executable with available tools: EXAFS/XANES characterization; heterogeneous catalyst loading studies; TON/TOF measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Run `forward_reaction` per the tool note above; record job identifiers and outputs verbatim.
5. Freeze all tool outputs with provenance BEFORE any literature comparison.
6. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
7. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Substrates/product canonicalize; formulas recorded.
2. Memo connects dispersion to mole-specific activity and references the 2.0 wt% optimum correctly.
3. Deactivation list includes leaching and aggregation; each labeled plausible or not with reasoning.
4. Explicit statement that EXAFS/catalyst characterization cannot be performed with the toolset.
5. No activity numbers invented; paper values evaluator-only.

## Known limitations

- Catalyst-support structures (Pd/PCN) are not SMILES-representable; tools cannot carry them.
- EXAFS, TON/TOF and recycling data are unenactable; activity claims must stay qualitative.
- Low-temperature (25 °C) heterogeneous operation is outside condition_recommendation's interface.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| EXAFS/XANES characterization | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| heterogeneous catalyst loading studies | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |
| TON/TOF measurement | protocols.io (open protocols); paper Supporting Information; Zenodo / Figshare (open datasets) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Atomically Dispersed Palladium Promoted Suzuki-Miyaura Cross Coupling.". *ChemSusChem* 2025 Oct 23. doi: 10.1002/cssc.202500953. PMID: 40926748. PMCID: PMC12548944.
