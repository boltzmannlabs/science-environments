# Benchmark: Tandem VHH domain order and linker design for a two-target construct

**Task ID:** `task_001_tandem_vhh_domain_order_linker_design`

**Task:** [Tandem VHH domain order and linker design for a two-target construct](../../../tasks/task_001_tandem_vhh_domain_order_linker_design/task.md)

## Published results and reference scope

- **Source:** Design of nanobody-based bispecific constructs by in silico affinity maturation and umbrella sampling simulations, Comput Struct Biotechnol J (2023), https://doi.org/10.1016/j.csbj.2022.12.021  
  Seven architectures Bsn1-Bsn7 comparing domain order and (GGGGS)2/3/5 and (EAAAK)2/3/5 linkers; PDB 5M2J (VHH2-TNFa) and 4GRW (37D5-IL23); ColabFold/AlphaFold2 modeling, Verify3D/ERRAT/Ramachandran checks, GROMACS 20 ns equilibration, HADDOCK docking, WHAM PMF; dG_bind values: Bsn3-1 to IL-23 -15, to TNF-a -35 kcal/mol; flexible intermediate-length linker favored over rigid
- **Source:** Structure-Guided Stapling of Dimeric Conformations and Linker Engineering Enhance Thermostability and Fine-Tune Activity of Bispecific VHH Cytokine Agonists, Pharmaceuticals (2026), https://doi.org/10.3390/ph19010120  
  Linker shorter than 4 residues distorts receptor dimerization; extension beyond 10 residues progressively hinders activity
- **Approved-format precedent:** VHH-based bispecific antibodies review, J Immunother Cancer Pract, PMC11057648  
  Caplacizumab: two VHH separated by three-alanine linker, short half-life 16-27 h; ozoralizumab: two anti-TNHa VHH plus anti-HSA VHH with G4S linkers, half-life 18 d; gefurulimab: anti-C5 VHH fused to anti-HSA VHH via G4Sx3; EGFR VHH 7D12 N-terminal position favored over Vd12 position in 6H4-7D12 constructs

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_001_tandem_vhh_domain_order_linker_design/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_001_tandem_vhh_domain_order_linker_design/cross_run/`, each with its own metric definitions and provenance.
