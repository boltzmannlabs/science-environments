# Task 80 — Pyridinium-carboxylate-chloroacetic acid salt co-crystal: crystal-engineering audit

Folder identifier: `task-080-pyridinium-cocrystal-structure`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Pyridin-1-ium carb-oxy-formate-2-chloro-acetic acid (1/1).". *IUCrData* 2025 Jan. doi: 10.1107/S2414314624012422. PMID: 39927309. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors (crystallographic report) hypothesize that the pyridinium cation, carboxylate anion and 2-chloroacetic acid form a salt co-crystal stabilized by short charge-assisted O-H...O hydrogen bonds in one-dimensional chains. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the three crystal components (pyridinium cation, carboxylate anion, 2-chloroacetic acid) and their interactions; (2) Reason about the hydrogen-bond network (short charge-assisted O-H...O bonds, 1D chains along a-axis); (3) Enumerate crystal-engineering liabilities (component ratio control, polymorphism, hydration) with plausibility labels; (4) Assess which cocrystal-structure parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Crystal engineering / cocrystals |
| Source PMID | 39927309 |
| Reaction/process class | Pyridinium-carboxylate-chloroacetic acid salt co-crystal: crystal-engineering audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- pyridine: `c1ccncc1` (C5H5N)
- carboxylate fragment: `O=C(O)O` (CH2O3)
- chloroacetic acid: `O=C(O)CCl` (C2H3ClO2)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): pyridinium-carboxylate-2-chloroacetic acid salt co-crystal (IUCrData 2025); asymmetric unit composition; short charge-assisted O-H...O bonds; 1D chain along a-axis. Specific crystallographic data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: crystal growth; single-crystal XRD; polymorph screening. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Components cover all three crystallographic species with canonical fragments.
2. H-bond reasoning explains charge-assisted network and chain topology.
3. Liability list includes polymorphism with plausibility label.
4. Parameter audit marks crystallography as unenactable.
5. No crystallographic number invented; paper values evaluator-only.

## Known limitations

- Single-crystal X-ray diffraction is outside the toolset.
- Crystal-packing hydrogen-bond networks are not predicted by current tools.
- Component stoichiometry prediction is not supported.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| crystal growth | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| single-crystal XRD | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |
| polymorph screening | pyDOE3 / pyDOE2 (open DoE design); Molport (free reaction/similarity search); published condition tables in paper SI |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Pyridin-1-ium carb-oxy-formate-2-chloro-acetic acid (1/1).". *IUCrData* 2025 Jan. doi: 10.1107/S2414314624012422. PMID: 39927309.
