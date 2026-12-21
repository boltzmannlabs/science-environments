# Task 95 — Generative deep learning for de novo antibiotic design: fragment-based generation audit

Folder identifier: `task-095-generative-antibiotic-design`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"A generative deep learning approach to de novo antibiotic design.". *Cell* 2025 Oct 16. doi: 10.1016/j.cell.2025.07.033. PMID: 40816267. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that a generative AI framework (fragment-based and/or structure-based generation) can design de novo antibiotics with structural novelty beyond existing libraries, addressing the antimicrobial resistance crisis. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate generative-design approaches (fragment-based generation, de novo molecule generation, library mining) with capability labels; (2) Map generation approach to structural-novelty and antibacterial-activity outcomes with reasoning; (3) Enumerate design liabilities (synthetic accessibility, toxicity prediction, resistance development) with plausibility labels; (4) Assess which AI-design parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | AI drug discovery / antibiotic design |
| Source PMID | 40816267 |
| Reaction/process class | Generative deep learning for de novo antibiotic design: fragment-based generation audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- beta-lactam core fragment: `O=C1CN2C(=O)N12` (C3H2N2O2)
- aminoglycoside fragment: `NC1OC(N)C(O)C(N)C1O` (C5H13N3O3)
- target fragment analog: `CC(N)=O` (C2H5NO)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): generative deep learning de novo antibiotic design (Cell 2025); fragment-based generation; structural novelty; antimicrobial resistance crisis. Specific activity data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: generative model training; antibacterial activity assay; resistance profiling. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Approaches cover >=3 types with capability labels.
2. Map links >=2 approaches to novelty/activity outcomes.
3. Liability list includes synthetic accessibility with plausibility label.
4. Parameter audit marks activity validation as unenactable.
5. No activity number invented; paper values evaluator-only.

## Known limitations

- Generative model training and activity validation are outside the toolset.
- Antibacterial activity prediction is not supported by current tools.
- De novo molecular generation beyond fragment enumeration is not available.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| generative model training | AutoDock Vina / Smina (open docking); RDKit + scikit-learn (open cheminformatics); ChEMBL (open bioactivity data); PDB (structures); Zenodo (open model checkpoints); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| antibacterial activity assay | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |
| resistance profiling | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data); protocols.io (open protocol repository); ChEMBL (open bioactivity data); PDB / UniProt (open structure & sequence data); journal SI / PubMed Central (open method details) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"A generative deep learning approach to de novo antibiotic design.". *Cell* 2025 Oct 16. doi: 10.1016/j.cell.2025.07.033. PMID: 40816267.
