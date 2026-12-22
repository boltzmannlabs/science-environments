# Task: TASK-005-binuclear-copper-tyrosinase-thermostability

## Description

Design variants of the tyrosinase from *Streptomyces cyaneofuscatus* strain Ms1 that improve predicted parent-relative folding stability while preserving metallochaperone-assisted copper loading, the binuclear active site and catalytic-pocket accessibility. Evaluate the parent and every proposed variant under matched conditions, then return a ranked shortlist supported by quantitative ΔΔG outputs.

## Target

**Parent nucleotide record:** GenBank `MF288894.1`  
**Metallochaperone:** MelC1, protein `ATX68183.1`, 136 amino acids  
**Tyrosinase:** MelC2, protein `ATX68182.1`, 276 amino acids  
**Canonical mutation numbering:** complete `ATX68182.1` positions 1–276  
**Catalytic centre:** binuclear copper site  
**Reference chemistry:** monophenol hydroxylation followed by oxidation of the resulting *o*-diphenol to an *o*-quinone  
**Primary objective:** Predicted tyrosinase folding ΔΔG optimization

## Design Constraints

- Retrieve and checksum MelC1 and MelC2 and verify that their translations agree with `MF288894.1`.
- Preserve a complete map among nucleotide, protein and structural residue numbering.
- Build or retrieve the correct tyrosinase maturation state with both copper ions and model MelC1 when needed to assess copper loading.
- Protect copper-coordinating histidines, catalytic-pocket residues, substrate-access routes and residues required for MelC1-mediated maturation.
- Screen single substitutions before constructing compatible combinations. Rebuild and independently evaluate every combination.
- Evaluate parent and variants using identical structure preparation, metal state and ΔΔG definitions.
- Treat copper-site, maturation and pocket preservation as constraints; folding ΔΔG is the only primary optimization and comparison endpoint.
- Do not search for previously reported optimized variants. If comparison controls are supplied, exclude them from the generated design set and label them only as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Input identity | Nucleotide/protein accessions, translations, hashes and residue mapping | Reject sequence, translation or numbering mismatches. |
| Folding stability | Parent and candidate ΔΔG, candidate-minus-parent value, units, sign convention and uncertainty | Rank only directly comparable ΔΔG values and require improvement beyond replicate or method noise. |
| Copper-site fidelity | Ligand retention, Cu–ligand distances, binuclear separation, coordination geometry and catalytic waters | Reject loss of a ligand, copper centre or parent-like geometry. |
| Maturation compatibility | MelC1 interaction, copper-loading access and maturation-state plausibility | Reject variants predicted to obstruct required chaperone-assisted loading. |
| Catalytic preservation | Pocket accessibility, substrate path, local strain and active-site organization | Use as a preservation constraint, not as a substitute stability score. |
| Candidate quality | Solubility, aggregation warnings, diversity, additivity and rank uncertainty | Rank eligible, nonduplicate variants and expose unresolved liabilities. |

## Expected Output

**Format:** `metalloenzyme_optimization_bundle`  
**Directory:** `results/TASK-005/run_001_tyrosinase_ddg_20261208/`

- `parent_inputs.json`: nucleotide and protein metadata, hashes, residue maps, maturation state, reaction and copper-site specification.
- `designed_sequences.fasta`: parent MelC1/MelC2 and proposed tyrosinase variants with unique identifiers.
- `variant_manifest.csv`: mutations, combination membership, rationale, eligibility and exclusion status.
- `metrics.json`: matched ΔΔG and preservation metrics with units, sign conventions, uncertainty and artifact provenance.
- `shortlist.csv`: separate single- and multi-mutant ranks, candidate-minus-parent ΔΔG and exclusion reasons.
- `benchmark_comparison.csv`: comparison metric, comparison value, new-run value, units, scope and comparability decision.
- `structures/`: prepared parent and shortlisted metallated or maturation-state structures with residue maps.
- `raw/`: raw ΔΔG, structure and supporting scoring outputs required to verify reported metrics.
- `report.md`: design rationale, supported stability improvements, maturation checks, nonadditivity and unresolved evidence.

## Important Instructions

- Select compatible methods independently; no particular design workflow is required.
- Do not substitute mutation-energy scores, trajectory RMSD, confidence scores, kinetic measurements or experimental temperatures for folding ΔΔG.
- Derive copper-site and structural tolerances from matched parent replicates.
- If a structural template, metal state, maturation model or ΔΔG method is uncertain, evaluate compatible alternatives and retain sensitivity and failure evidence.
- Preserve method-specific rankings when compatible ΔΔG methods disagree.
- Never copy comparison values into new-run result fields.
- Predicted folding stabilization does not establish experimental thermostability, copper loading or catalytic activity.
