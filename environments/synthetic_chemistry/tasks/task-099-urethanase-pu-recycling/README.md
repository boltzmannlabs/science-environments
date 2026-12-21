# Task 99 — Glycolysis-compatible urethanases for polyurethane recycling: GNN-guided enzyme engineering audit

Folder identifier: `task-099-urethanase-pu-recycling`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Glycolysis-compatible urethanases for polyurethane recycling.". *Science (New York, N.Y.)* 2025 Oct 30. doi: 10.1126/science.adw4487. PMID: 41166494. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that graph neural network (GNN)-based recommendation (GRASE) of active and stable enzymes identifies urethanases that remain efficient under industrial glycolysis conditions, enabling chemo-enzymatic polyurethane recycling. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Document the polyurethane recycling challenge (cross-linked structure, stable urethane bonds, glycolysis conditions); (2) Trace the GRASE GNN approach (enzyme recommendation, activity/stability co-optimization) and its advantage over trial-and-error engineering; (3) Enumerate enzymatic liabilities (thermal stability, glycol tolerance, product inhibition) with plausibility labels; (4) Assess which enzyme-engineering parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Polymer recycling / enzymatic depolymerization |
| Source PMID | 41166494 |
| Reaction/process class | Glycolysis-compatible urethanases for polyurethane recycling: GNN-guided enzyme engineering audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- urethane fragment: `CCNC(=O)OCC` (C5H11NO2)
- ethylene glycol: `OCCO` (C2H6O2)
- active-site fragment analog: `NC(CC(=O)O)C(=O)O` (C4H7NO4)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): glycolysis-compatible urethanases for PU recycling (Science 2025); GRASE GNN-based enzyme recommendation; industrial glycolysis conditions; chemo-enzymatic recycling. Specific activity data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: enzyme engineering; glycolysis testing; GNN model training. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Recycling challenge documented (urethane stability, glycolysis).
2. GRASE memo explains GNN-based enzyme recommendation logic.
3. Liability list includes glycol tolerance with plausibility label.
4. Parameter audit marks enzyme screening as unenactable.
5. No activity number invented; paper values evaluator-only.

## Known limitations

- Enzyme engineering and recycling experiments are outside the toolset.
- Enzyme structures are not SMILES-representable.
- GNN-guided enzyme recommendation is not available in current toolset.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| enzyme engineering | protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| glycolysis testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| GNN model training | AutoDock Vina / Smina (open docking); RDKit + scikit-learn (open cheminformatics); ChEMBL (open bioactivity data); PDB (structures); Zenodo (open model checkpoints) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Glycolysis-compatible urethanases for polyurethane recycling.". *Science (New York, N.Y.)* 2025 Oct 30. doi: 10.1126/science.adw4487. PMID: 41166494.
