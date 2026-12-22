# Task: TASK-004-zinc-carbonic-anhydrase-stability

## Description

Design variants of the α-carbonic anhydrase from *Nitratiruptor tergarcus* that improve predicted parent-relative folding stability while preserving the native zinc site, catalytic-water network and dimeric assembly. Evaluate the parent and every proposed variant under matched conditions, then return a ranked shortlist supported by quantitative ΔΔG outputs.

## Target

**Canonical protein:** NCBI RefSeq `WP_084275285.1`  
**Sequence length:** 249 amino acids  
**Sequence SHA-256:** `6de8cc7c8638bb5c1e0494fc97e4a204ac6e10072cbc69e98d798dd678b92eba`  
**Canonical numbering:** complete precursor positions 1–249  
**Functional state:** homodimer  
**Catalytic metal:** Zn(II)  
**Reaction:** CO₂ + H₂O ⇌ HCO₃⁻ + H⁺  
**Required active-site features:** three protein zinc ligands, zinc-bound water or hydroxide, hydrophobic CO₂-recognition region and proton-transfer network  
**Primary objective:** Predicted folding ΔΔG optimization

## Design Constraints

- Retrieve the exact RefSeq sequence and verify its length and checksum. Use precursor positions 1–249 for every mutation.
- If a mature-chain model removes a signal peptide, record the boundary and preserve a complete mature-to-precursor residue map.
- Build and evaluate a dimeric metallated structure with explicit Zn(II), catalytic water or hydroxide and justified protonation states.
- Protect native zinc ligands, essential proton-transfer residues, substrate-recognition residues and indispensable dimer-interface contacts.
- Screen single substitutions before constructing compatible combinations. Rebuild and reassess every combination rather than assuming additivity.
- Evaluate parent and candidates using identical structures, oligomeric state, preparation and ΔΔG definitions.
- Treat zinc-site, catalytic-network and dimer preservation as constraints; folding ΔΔG is the only primary optimization and comparison endpoint.
- Do not search for previously reported optimized variants. If comparison controls are supplied, exclude them from the generated design set and label them only as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Input identity | RefSeq accession, length, checksum, processing boundary and residue map | Reject sequence or numbering mismatches. |
| Folding stability | Parent and candidate ΔΔG, candidate-minus-parent value, units, sign convention and uncertainty | Rank only directly comparable ΔΔG values and require improvement beyond replicate or method noise. |
| Zinc-site fidelity | Ligand retention, Zn–ligand distances, coordination geometry and catalytic-water occupancy | Reject loss of a ligand, water network or parent-like geometry. |
| Dimer integrity | Interface contacts, buried area, clashes and local strain | Reject material disruption of the required dimeric state. |
| Catalytic preservation | Pocket shape, proton-transfer network, CO₂-recognition region and access | Use as preservation evidence, not as a substitute stability objective. |
| Candidate quality | Solubility, aggregation warnings, diversity and rank uncertainty | Rank eligible, nonduplicate variants and expose unresolved liabilities. |

## Expected Output

**Format:** `metalloenzyme_optimization_bundle`  
**Directory:** `results/TASK-004/run_001_ca_zn_ddg_20261208_1330/`

- `parent_inputs.json`: RefSeq metadata, sequence hash, processing decision, dimer mapping, reaction and zinc-site specification.
- `designed_sequences.fasta`: parent and proposed single- and multi-mutant sequences with unique identifiers.
- `variant_manifest.csv`: mutations, combination membership, rationale, eligibility and exclusion status.
- `metrics.json`: matched ΔΔG and preservation metrics with units, sign conventions, uncertainty and artifact provenance.
- `shortlist.csv`: separate single- and multi-mutant ranks, candidate-minus-parent ΔΔG and exclusion reasons.
- `benchmark_comparison.csv`: comparison metric, comparison value, new-run value, units, scope and comparability decision.
- `structures/`: prepared parent and shortlisted dimeric metallated structures with residue maps.
- `raw/`: raw ΔΔG, structure and supporting scoring outputs required to verify the metrics.
- `report.md`: design rationale, supported stability improvements, nonadditivity, preservation checks and unresolved evidence.

## Important Instructions

- Select compatible methods independently; no particular design workflow is required.
- Do not substitute mutation-energy scores, trajectory metrics, confidence scores, kinetic measurements or experimental temperatures for folding ΔΔG.
- Derive zinc-site and dimer tolerances from matched parent replicates.
- If precursor processing, metal placement, hydration or ΔΔG methods are uncertain, evaluate compatible alternatives and report sensitivity rather than silently selecting one.
- Preserve method-specific rankings when compatible ΔΔG methods disagree.
- Never copy comparison values into new-run result fields.
- Predicted folding stabilization does not establish experimental thermostability or retained catalytic activity.
