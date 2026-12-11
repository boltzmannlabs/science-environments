# Task 112 — Potential-switchable viscoelasticity of BSA protein nanolayers at water|fluorous interfaces: control audit

Folder identifier: `task-112-potential-switchable-protein-nanolayer`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Potential-Switchable Viscoelasticity of Protein Nanolayers at a Liquid/Liquid Interface.". *Langmuir : the ACS journal of surfaces and colloids* 2025 Jul 15. doi: 10.1021/acs.langmuir.5c01819. PMID: 40590953. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that protein nanolayers (BSA) at a water/fluorous electrochemical liquid|liquid interface exhibit potential-switchable static and dynamic viscoelasticity, controlled by the phase-boundary potential difference (EFW) with hydrophobic ionic-liquid supporting electrolyte, measured by interfacial rheology and neutron reflectometry. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the protein-nanolayer system (water pH 7.4 BSA, fluorous phase with hydrophobic IL, EFW control) and the two characterization methods (IRM, neutron reflectometry); (2) Map the phase-boundary potential to static and dynamic viscoelastic changes with reasoning; (3) Enumerate system liabilities (interface fouling, potential-window limits, IL partitioning) with plausibility labels; (4) Assess which interfacial-biophysics parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Interfacial biophysics / fluorous liquid-liquid systems |
| Source PMID | 40590953 |
| Reaction/process class | Potential-switchable viscoelasticity of BSA protein nanolayers at water|fluorous interfaces: control audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- fluorous solvent fragment: `FC(F)(F)C(F)(F)C(F)(F)F` (C3F8)
- hydrophobic IL fragment (imidazolium): `CCCCn1cc[n+](C)c1` (C8H15N2+)
- water: `O` (H2O)
- alanine fragment: `CC(N)C(=O)O` (C3H7NO2)
- phenylalanine fragment: `NC(Cc1ccccc1)C(=O)O` (C9H11NO2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): potential-switchable viscoelasticity of BSA protein nanolayers at water|fluorous interface (Langmuir 2025); interfacial rheological measurement and neutron reflectometry; hydrophobic ionic liquid supporting electrolyte; EFW control. Specific data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: interfacial rheology measurement; neutron reflectometry; potential control experiments. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. System documented (W|F interface, BSA, IL, EFW control).
2. Map links phase-boundary potential to viscoelastic switching.
3. Liability list includes IL partitioning with plausibility label.
4. Parameter audit marks IRM/NR measurement as unenactable.
5. No rheology number invented; paper values evaluator-only.

## Known limitations

- Interfacial rheology and neutron reflectometry are outside the toolset.
- Protein nanolayer structure is not SMILES-representable.
- Potential-dependent viscoelasticity prediction is not supported.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| interfacial rheology measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| neutron reflectometry | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| potential control experiments | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Potential-Switchable Viscoelasticity of Protein Nanolayers at a Liquid/Liquid Interface.". *Langmuir : the ACS journal of surfaces and colloids* 2025 Jul 15. doi: 10.1021/acs.langmuir.5c01819. PMID: 40590953.
