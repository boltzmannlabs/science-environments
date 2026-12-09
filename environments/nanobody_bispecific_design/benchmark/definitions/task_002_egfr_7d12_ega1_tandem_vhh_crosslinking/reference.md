# Benchmark: EGFR 7D12 x EGA1 tandem VHH design with dual-epitope cross-linking geometry

**Task ID:** `task_002_egfr_7d12_ega1_tandem_vhh_crosslinking`

**Task:** [EGFR 7D12 x EGA1 tandem VHH design with dual-epitope cross-linking geometry](../../../tasks/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/task.md)

## Published results and reference scope

- **Source:** OFAntibody: De novo design of monoclonal and bispecific antibodies, arXiv 2610.09548 (2026), https://arxiv.org/abs/2610.09548  
  EGFR 7D12xEgA1 tandem VHH task from PDB 4KRL and 4KRO; (GGGGS)4 linker in 4KRL-linker-4KRO order; 100 sampled structures x 8 ProteinMPNN sequences; Rosetta side-chain packing; hotspot pass 100%, CDR interaction pass 68%, energy pass 13%; hotspot satisfied when min Ca-to-arm-atom distance <9 A with >60% coverage per interface; energy pass when both arms <= reference Rosetta interface energy
- **Source:** Engineering tandem VHHs to target different epitopes to enhance antibody-dependent cell-mediated cytotoxicity, PMC13145349  
  7D12 and EGA1 crystal structures 4KRL/4KRO; 43 A distance between 7D12 C-term and EGA1 N-term when bound to one EGFR versus ~38 A inter-VHH distance, so tandem arms prefer two distinct EGFR molecules; GGGGSGGGGS linker; tandem format gave stronger ADCC than mono/bivalent formats
- **Method:** Rosetta InterfaceAnalyzer, https://docs.rosettacommons.org/  
  Interface energies, burial and packing assessment with defined chain groups

The published values above describe their source campaigns and populations. They are numerical references for this task, not acceptance thresholds for a single candidate, and they remain separate from any newly computed measurements.

## Metric definitions and comparison rules

- Preserve each source metric's definition, units, score direction, variant population and valid-score coverage.
- Compare candidate and reference under matched conditions: same partner selections, scoring protocol, structure preparation and atom selections.
- Keep source-era and current versions of a method separate unless equivalence is established.
- Report missing inputs, invalid structures, failed eligibility gates and non-comparable endpoints explicitly.
- Workflow closure does not imply a valid candidate, paper-equivalent benchmark reproduction or experimental efficacy.

## Workflow results

No execution records exist for this task yet. Completed workflow values belong under `results/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/<run_id>/` and task-level comparisons under `benchmark/evaluation/task_002_egfr_7d12_ega1_tandem_vhh_crosslinking/cross_run/`, each with its own metric definitions and provenance.
