# Task 59 — Amino-thiourea organocatalytic asymmetric B(sp2)-to-B(sp3) transformation: stereogenic-boron feasibility audit

Folder identifier: `task-059-aminourea-boron-sp3`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Organocatalytic iminium-assisted asymmetric B(sp²)-to-B(sp³) transformation.". *Nature communications* 2025 Nov 25. doi: 10.1038/s41467-025-65393-9. PMID: 41290572. PMCID: PMC12647797. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that amino-thiourea organocatalysis can directly construct a stereogenic tetracoordinate B(sp3) center from a flat B(sp2) precursor via iminium activation, where previously only substrate-controlled or metal-catalyzed desymmetrization routes existed. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Verify canonical identities of the B(sp2) boron precursor and the tetracoordinate B(sp3) product; (2) Trace the iminium-activation logic that converts planar boron to stereogenic boron and compare with the paper's approach; (3) Enumerate competing pathways (racemic background, boronate over-addition, catalyst deactivation) with plausibility labels; (4) Assess which organocatalytic/main-group parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Organocatalysis / main-group asymmetric synthesis |
| Source PMID | 41290572 |
| Reaction/process class | Amino-thiourea organocatalytic asymmetric B(sp2)-to-B(sp3) transformation: stereogenic-boron feasibility audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- boronic ester B(sp2) analog: `c1ccc(OB(c2ccccc2)c2ccccc2)cc1` (C18H15BO)
- aminourea catalyst fragment: `NC(=O)Nc1ccccc1` (C7H8N2O)
- pinacol boronate fragment: `CC(C)(C)OB1OC(C)(C)O1` (C7H15BO3)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): amino-thiourea organocatalytic asymmetric B(sp2)-to-B(sp3) transformation (Nat. Commun. 2025); first catalytic enantioselective construction of stereogenic tetracoordinate boron; iminium activation; tetracoordinate boron dyes. Exact ee data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity
- Boltzmann `retrosynthesis` (`target_mol` = product/target SMILES)

Not executable with available tools: organocatalytic asymmetric boronation; stereogenic-boron characterization; ee measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Run `retrosynthesis` per the tool note above; record job identifiers and outputs verbatim.
4. Freeze all tool outputs with provenance BEFORE any literature comparison.
5. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
6. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. B(sp2) and B(sp3) analogs canonicalize; B valence change documented.
2. Mechanism memo explains iminium activation of planar boron with reasoning.
3. Competing list includes racemic background with plausibility label.
4. Parameter audit marks organocatalyst/light-free execution as unenactable.
5. No ee invented; paper values evaluator-only.

## Known limitations

- Organocatalyst and boron stereochemistry are not tool-representable.
- Stereogenic boron centers cannot be enumerated by SMILES-based planning tools.
- Enantioselectivity prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| organocatalytic asymmetric boronation | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Reaxys / SciFinder (subscription; method & precedent lookup); Google Patents / Espacenet (free process patents) |
| stereogenic-boron characterization | Materials Project / ICSD (subscription) / C2DB (open materials data); paper SI + Zenodo/Figshare (open instrument data) |
| ee measurement | CCDC / PDB (crystal structures; CCDC subscription); NMRShiftDB2 / ACDE-free NMRium (open NMR data); NIST Chemistry WebBook + SDBS/AIST (free reference spectra) |

## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Organocatalytic iminium-assisted asymmetric B(sp²)-to-B(sp³) transformation.". *Nature communications* 2025 Nov 25. doi: 10.1038/s41467-025-65393-9. PMID: 41290572. PMCID: PMC12647797.
