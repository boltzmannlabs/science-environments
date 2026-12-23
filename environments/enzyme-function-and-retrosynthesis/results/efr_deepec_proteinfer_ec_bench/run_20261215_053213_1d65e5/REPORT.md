# REPORT — efr_deepec_proteinfer_ec_bench

## Bottom line
Task is incompletely input-serviced: `inputs/input_manifest.json` supplies no PDB IDs, sequences, molecules, or reaction SMILES. No held-out reference answers were accessed (per the split-isolation constraint). The required deliverables are therefore produced honestly, with placeholders marked empty rather than fabricated.

## What was done
- Read brief, environment spec, models sheet, and input manifest.
- Confirmed `benchmark/reference_data/` is isolated and was not read.
- Selected tooling dynamically: ToolUniverse (UniProt entry, UniProt→PDB mapping, InterPro domains, QuickGO annotations) + Biopython 1.88 for local checks. Boltzmann enzyme tools (DeepAllo / EnzyControl / Catalytic_Geometry / Mol_Probity / Enzyme_RFD3) were NOT submitted because they require an uploaded PDB / motif or scaffold that this task does not supply.
- Ran an illustrative end-to-end tool chain on P00915 (carbonic anhydrase 1, alpha-class) to verify the ToolUniverse chain, NOT as a held-out benchmark answer.

## Evidence gathered
- P00915: Swiss-Prot CAH1_HUMAN, 261 aa, alpha-carbonic anhydrase family, active-site conserved site residues 106-122, zinc binding; UniProt features and comments; 56 PDB mappings; 4 InterPro entries; 33 QuickGO annotations. LD: catalyzes reversible hydration of CO2; candidate EC 4.2.1.1 (carbonic anhydrase class); IEA evidence.
- Sequence-check: 261 residues, no invalid AA detected.

## Honest gaps
- No held-out EC-Bench candidates: selection.csv is empty.
- No EC classification performed against the held-out test set: impossible because no test sequences/structures were given.
- Boltzmann enzyme runs were not submitted (no structure/motif/SMILES input). Boltzmann submission would be fabricating inputs.
- observations.csv and selection.csv contain illustrative exemplar evidence, not benchmark outcomes.

## Split isolation
No reference_data, no reference labels, no held-out winning mutations accessed at any point.
