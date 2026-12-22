# Task: TASK-002-polyethylene-laccase-fusion-optimization

## Description

Design laccase–CBM1 fusion constructs predicted to improve association with polyethylene-like hydrocarbon surfaces while retaining catalytic competence, fold quality and native multicopper coordination. Evaluate every fusion against its matched unfused parent under identical conditions and return a ranked, diverse shortlist supported by actual computational outputs.

## Target

**Core sequence candidates:**

- *Fusarium venenatum*: GenBank protein `CEI66207.1`, 672 amino acids
- *Stenotrophomonas acidaminiphila*: RefSeq protein `WP_182335395.1`, 617 amino acids
- *Salipaludibacillus agaradhaerens*: RefSeq protein `WP_078579868.1`, 276 amino acids

**CBM1 domains, using inclusive UniProt coordinates:**

- `A2R5N0`, residues 373–409
- `A1C4H2`, residues 315–351
- `B8NIV9`, residues 19–54
- `Q5BCX8`, residues 319–355
- `A0A1D8EJG8`, residues 20–55
- `P62694`, residues 477–513

**Hydrocarbon models:** dodecane, `CCCCCCCCCCCC`; eicosane, `CCCCCCCCCCCCCCCCCCCC`  
**Cofactors:** complete native multicopper complement for each credible core enzyme  
**Objective:** Improve hydrocarbon association while preserving turnover, stability and copper-site fidelity

## Design Constraints

- Retrieve the exact versioned core records and canonical UniProt records, save checksums and retain source-to-construct residue maps.
- Treat the three core records as putative candidates. Verify the multicopper-oxidase fold, copper-binding motifs and viable copper complement before fusion design; retain rejected cores in the audit.
- Extract only the stated CBM1 ranges. Do not substitute the complete multidomain source proteins.
- Generate N- and C-terminal orientations, direct fusions where geometrically credible, flexible-linker fusions and at least one linker-length alternative for promising pairs.
- Retain every unfused core as a matched control. Document signal-peptide inclusion or removal and preserve changes in construct numbering through explicit maps.
- Reject constructs with domain overlap, inaccessible termini, severe linker strain, fold disruption, copper-site damage or unresolved clashes.
- Treat dodecane and eicosane as finite polyethylene proxies; do not claim that their predicted binding directly measures bulk-polyethylene degradation.
- Do not search for previously reported optimized constructs. If comparison controls are supplied, exclude them from the generated design set and label them only as controls.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Input and construct identity | Source accessions, CBM boundaries, linker sequence, orientation, checksums and residue maps | Reject constructs with unresolved provenance or boundaries outside the declared inputs. |
| Hydrocarbon association | Matched binding ΔG for dodecane and eicosane; derived `Kd` only when justified; candidate-minus-parent values | Keep ligand-specific results separate and state the conversion equation, temperature, units and sign convention. |
| Predicted turnover | Hydrocarbon-conditioned `log10(kcat / s^-1)` and `kcat` in s⁻¹ for each ligand, with uncertainty | Compare identical inputs; treat values as model predictions rather than established polyethylene kinetics. |
| Stability and developability | Quantitative stability endpoint, solubility, hydropathy and aggregation warnings | Reject severe deterioration beyond matched-parent variation. |
| Copper-site fidelity | Ligand retention, copper distances, coordination number and geometry | Reject constructs outside parent-derived coordination tolerances. |
| Fusion quality | Domain confidence, linker strain, clashes, accessible hydrophobic surface and ligand pose uncertainty | Assess core, linker, CBM and interface quality separately. |
| Candidate quality | Diversity, replicate spread, ligand consistency and Pareto rank | Return eligible, nonduplicate constructs and expose trade-offs. |

## Expected Output

**Format:** `metalloenzyme_optimization_bundle`  
**Directory:** `results/TASK-002/run_001_pe_laccase_cbm1_fusion_20261208_131132/`

- `parent_inputs.json`: source records, sequence hashes, CBM boundaries, ligand definitions, metal specifications and preparation decisions.
- `designed_sequences.fasta`: unfused controls and fusion sequences with unique identifiers.
- `variant_manifest.csv`: core, CBM, orientation, linker, signal-peptide decision, residue mapping and exclusion status.
- `metrics.json`: matched binding, turnover, stability, developability and copper-site outputs with units, uncertainty and provenance.
- `shortlist.csv`: ligand-specific and overall ranks, candidate-minus-parent values, Pareto status and exclusion reasons.
- `benchmark_comparison.csv`: comparison metric, comparison value, new-run value, units, scope and comparability decision.
- `structures/`: metallated parents and shortlisted fusion/ligand complexes.
- `raw/`: raw structure, docking, prediction and scoring outputs required to verify reported metrics.
- `report.md`: design rationale, supported improvements, ligand-specific trade-offs and unresolved evidence.

## Important Instructions

- Select compatible methods independently; no particular design workflow is required.
- Keep docking scores, binding ΔG, `Kd`, `Km` and `kcat` scientifically distinct.
- Evaluate each fusion and its unfused parent under identical preparation and scoring conditions.
- Repeat stochastic calculations with recorded seeds and report pose and rank stability.
- If a core, fusion orientation or linker fails, explore the other declared cores, termini, linkers or domain-compatible alternatives and retain the failure evidence.
- Never copy comparison values into new-run result fields.
- Computational association with soluble hydrocarbons does not establish polyethylene oxidation or degradation.
