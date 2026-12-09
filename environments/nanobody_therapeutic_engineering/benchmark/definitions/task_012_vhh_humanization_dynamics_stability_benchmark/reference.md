# Benchmark: VHH humanization impact on dynamics and stability (MD-based assessment)

**Task ID:** `task_012_vhh_humanization_dynamics_stability_benchmark`

**Task:** [VHH humanization impact on dynamics and stability (MD-based assessment)](../../../tasks/task_012_vhh_humanization_dynamics_stability_benchmark/task.md)

## Published results and reference scope

- **Source:** Evaluation of the Potential Impact of In Silico Humanization on VHH Dynamics, Int J Mol Sci 24(19): 14586 (2023), https://doi.org/10.3390/ijms241914586  
  Case studies comparing in silico humanized VHH variants (e.g. VH-h_seq and VH-h_str from PDB 1OP9 with 12 mutations including CDR3 A95R and FR4 E116L) against wild-type; assessment of dynamics changes induced by humanization; mutation-level characterization of structural impact.
- **Source:** On the humanization of VHHs: Prospective case studies, experimental and computational characterization of structural determinants for functionality, Protein Sci (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11487682/  
  SAR analysis: humanization of non-CDR, non-Vernier and non-Hallmark zone residues did not affect binding affinity; Vernier zone residue V87L reduced binding affinity by factor of ≤5 (matched molecular pairs); Hallmark signature FARS (positions 42, 49, 50, 52 IMGT): Ala49, Arg50, Ser52 mutable without impact (S52W even slightly positive); F42V consistently reduced binding affinity; best compromise variant VHH2-v1.16 KD 4.7 nM vs 2.9 nM parental after simultaneous humanization of 5 Vernier/Hallmark residues; increased human-likeness does not per se guarantee reduced immunogenicity.
- **Method:** Molecular dynamics + per-residue flexibility analysis + matched molecular pair SAR  
  RMSF and packing comparison wild-type vs humanized; CDR3 conformation retention checks; affinity-impact accounting per mutation class.

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_012_vhh_humanization_dynamics_stability_benchmark/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_012_vhh_humanization_dynamics_stability_benchmark/cross_run/`, each with its own metric definitions and provenance.
