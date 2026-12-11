# Task 106 — Hydrophilic pyrene-based COFs (COF-JLU71/72): hydrogen-bond-network and water-splitting audit

Folder identifier: `task-106-hydrophilic-pyrene-cof-h2`. Use this same identifier for any matching benchmark or results artifacts.

## Paper reference

"Hydrophilic Engineering of Pyrene-Based COFs for Enhanced Photocatalytic Hydrogen Evolution.". *Macromolecular rapid communications* 2025 Nov. doi: 10.1002/marc.202500470. PMID: 40820241. Grounded via PubMed abstract and metadata (full text not accessible at authoring time; limitation disclosed in Known limitations).

## Scientific problem and hypothesis

The authors hypothesize that incorporating hydroxyl (COF-JLU71) and methoxy (COF-JLU72) groups into the 2D Schiff-base pyrene-benzothiadiazole framework builds hydrogen-bond networks, tunes photostructure, enhances hydrophilicity and improves photocatalytic water-splitting (H2-evolution) efficiency. Hypothesis to be tested.

## Task objective

Given the structural inputs below, the agent must: (1) Enumerate the COF-JLU71/JLU72 design elements (pyrene tetraaldehyde node, benzothiadiazole-dianiline linker, OH vs OMe decoration) with structure labels; (2) Map the hydrophilic functionalization to hydrogen-bond network formation, hydrophilicity and photocatalytic water-splitting efficiency with reasoning; (3) Enumerate design liabilities (linkage photolability, crystallinity loss from decoration, charge recombination) with plausibility labels; (4) Assess which COF-photocatalysis parameters are tool-representable versus unenactable. All literature values are held evaluator-only; model outputs must be reported as predictions, never as measurements.

## Input specification

| Field | Value |
|---|---|
| Task domain | Covalent organic frameworks / photocatalytic H2 |
| Source PMID | 40820241 |
| Reaction/process class | Hydrophilic pyrene-based COFs (COF-JLU71/72): hydrogen-bond-network and water-splitting audit |
| Reference basis | PubMed abstract + metadata |
| Blinding | structural inputs visible; all literature yields/efficiency data withheld from the agent-facing workflow |

Canonical SMILES (RDKit verified, canonicalized):

- pyrene tetraaldehyde node fragment: `O=Cc1cc2ccc3c(C=O)c(C=O)cc4ccc(c1C=O)c2c43` (C20H10O4)
- 4-hydroxybenzaldehyde fragment: `O=Cc1ccc(O)cc1` (C7H6O2)
- 4-methoxybenzaldehyde fragment: `COc1ccc(C=O)cc1` (C8H8O2)
- benzothiadiazole-dianiline linker fragment: `Nc1cc2ncsc2cc1N` (C7H7N3S)

## Literature reference data (evaluator-only; not shown to the agent)

Paper facts (evaluator-only): hydrophilic pyrene-based COFs COF-JLU71 (OH) and COF-JLU72 (OMe) (Macromol. Rapid Commun. 2025); Schiff-base condensation with 4,4'-(benzo[c][1,2,5]thiadiazole-4,7-diyl)dianiline; H-bond networks; enhanced hydrophilicity; improved photocatalytic water splitting. Specific H2 data held evaluator-only.

## Available tools

- RDKit: molecular validation, canonical identity

Not executable with available tools: COF synthesis; photocatalysis testing; H2-evolution measurement. Those are unavailable; do not approximate them with other tools.

## Workflow requirements

1. RDKit-parse and canonicalize every supplied structure; record canonical SMILES and molecular formula.
2. Execute the tasks listed in the objective using only the tools marked available above.
3. Freeze all tool outputs with provenance BEFORE any literature comparison.
4. Compare predicted structures/routes/analyses against the evaluator-only reference data; classify each comparison as match / mismatch / not-testable.
5. Report every unenactable capability explicitly; never fabricate experimental results, yields or efficiency numbers.

## Expected outputs and acceptance criteria

1. Design elements cover >=3 components with structural fragments.
2. Map links hydrophilic decoration to H-bond network and water-splitting efficiency.
3. Liability list includes charge recombination with plausibility label.
4. Parameter audit marks COF synthesis and photocatalysis testing as unenactable.
5. No H2-evolution number invented; paper values evaluator-only.

## Known limitations

- COF synthesis and photocatalytic testing are outside the toolset.
- COF periodic frameworks are not SMILES-representable.
- Water-splitting efficiency prediction is not supported by current tools.
- Full text of the source paper was not accessible at authoring time; the task is grounded on the PubMed abstract and metadata, and any statement that goes beyond the abstract is a hypothesis to be tested, not a literature fact.

## Public tools and sources for unenacted capabilities

The Boltzmann toolset cannot enact the capabilities below, but the following publicly available tools/databases support planning, mechanism evaluation and post-hoc verification (they do not replace physical execution):

| Unenacted capability | Public tools / sources |
|---|---|
| COF synthesis | protocols.io (open protocol repository); Organic Syntheses / journal Supporting Information (free method texts); Google Patents / Espacenet (free process patents) |
| photocatalysis testing | journal Supporting Information / PubMed Central (open data); ChEMBL / NIST Chemistry WebBook (open compound & spectral data); protocols.io (open methods) |
| H2-evolution measurement | NIST Chemistry WebBook + SDBS/AIST (free reference spectra); CCDC / PDB (structural data; CCDC subscription); Zenodo / Figshare / journal SI (open instrument data) |


## Known blinding issue

Standard practice: agent-facing workflow runs in blind mode (evaluator-only reference data withheld). If the agent sees the reference data before execution, the benchmark is no longer blind and must be re-run.

## References

"Hydrophilic Engineering of Pyrene-Based COFs for Enhanced Photocatalytic Hydrogen Evolution.". *Macromolecular rapid communications* 2025 Nov. doi: 10.1002/marc.202500470. PMID: 40820241.
