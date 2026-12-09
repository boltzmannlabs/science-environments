# Execution Log — TASK-001 / RUN-20261203-001

## Stage 1: Source paper verification
- Fetched Bai et al. 2022 (Comput Struct Biotechnol J 21:601-613) from PMC (PMC9822835).
- Extracted Table 4 (7 constructs), Table 5 (9 ΔGbind values), Table 6 (FoldX energies), and Bsn3-1/Bsn3-3 distinction.
- Verified Table 5 values against benchmark/reference_data/published_metrics.csv (9 records for TASK-001).

## Stage 2: Molecular inputs
- Downloaded 5M2J.pdb (VHH2-TNF-alpha) and 4GRW.pdb (37D5-IL-23) from files.rcsb.org.
- SHA-256 verified; inputs copied to runs/.../inputs/.

## Stage 3: Sequence reconstruction
- 5M2J: chain A (TNF-alpha) 139 aa, chain D (VHH2) 115 aa.
- 4GRW: chain A (IL-23 alpha p19) 130 aa, chain B (IL-23 beta p40) 293 aa, chain F (37D5) 125 aa.
- Verified substitution positions (VHH2 E50/T53; 37D5 Y31/Y108) by direct coordinate lookup.

## Stage 4: Construct assembly and checks
- Applied source-mapped substitutions and Table 4 linkers.
- Bsn2 keeps reported GGGSGGGGS spelling.
- Distinguished Bsn3-1 (VHH2-side (GGGGS)3) from Bsn3-3 (not in benchmark scope).
- All 7 constructs pass substitution-position and construct-boundary validation.

## Stage 5: Benchmark comparison
- Published Table 5 values preserved as source observations (no fresh PMF computed).
- Missing IL-23 combinations (Bsn2, Bsn4, Bsn5, Bsn6, Bsn7) remain unavailable.

## Stage 6: Output organization
- config/tasks/TASK-001-.../RUN-20261203-001.json created.
- runs/.../run.json, resolved_config.json, input_manifest.json, workflow.md created.
- results/.../sequences.fasta, candidates.csv, metrics.csv, constructs_data.json, REPORT.md, provenance.json created.
- benchmark/evaluation/TASK-001-.../RUN-20261203-001/comparison.md, benchmark_comparison.csv, provenance.json created.
- src/constructs.py created (reusable construct definitions).

## Status
Completed. No de novo PMF simulation performed; source-mapped panel verified.


## Stage 5: Boltz-2 structure predictions (2026-12-07)

All 9 Boltz-2 structure prediction jobs submitted, completed, and downloaded:

| Complex | doc_id | Models | pLDDT |
|---------|--------|--------|-------|
| Bsn1+TNF | 6b163f5d53fd646b9b79fc9b | 1 | 81.8 |
| Bsn1+IL-23 | 6b16414d53fd646b9b79fcfa | 2 | 83.4 |
| Bsn2+TNF | 6b164156a3ebe760abd8cf9c | 1 | 82.2 |
| Bsn3-1+IL-23 | 6b1642ffa3ebe760abd8cffd | 2 | 82.3 |
| Bsn3-1+TNF | 6b164308c6a4dbe3fbcf115b | 1 | 83.1 |
| Bsn4+TNF | 6b164581774c7c28d6a0eae0 | 1 | 79.3 |
| Bsn5+TNF | 6b16458a53fd646b9b79fdf3 | 1 | 84.0 |
| Bsn6+TNF | 6b16469ec6a4dbe3fbcf1236 | 1 | 85.3 |
| Bsn7+TNF | 6b1646a60ad16cc086cefabf | 1 | 82.8 |

PDB files extracted to runs/.../boltz2_results/. All constructs show good confidence (pLDDT 79.3-85.3).
Boltz-2 predicts structure, not binding affinity; published PMF values remain the binding benchmark.


## Stage 6: Multi-workflow analysis (2026-12-07, open-source tools)

Six workflows executed with BioPython/NumPy/SciPy (no MD engines available on this host):

1. Boltz-2 structure prediction (remote API) — 9/9 complexes, pLDDT 79.3-85.3
2. Interface contact analysis (CA-atom distance matrices, 8 Å) — 34-60 contacts/complex
3. Sequence validation (BioPython PPBuilder) — 8/9 at 100% identity
4. Buried surface area (ShrakeRupley, atom-level) — 1641-3055 Å²; initial chain-level result (0 Å²) was an artifact, corrected
5. Domain geometry (centroids, radius of gyration) — inter-domain distance 24.3-37.2 Å; rigid EAAAK linkers separate domains more than flexible GGGGS
6. Integrated comparison — integrated_workflow_results.csv (7 constructs × 61 fields)

Correlations: BSA vs published ΔG r=-0.001 (structure does not predict affinity); BSA vs pLDDT r=-0.659.

New artifacts (results/.../RUN-20261203-001/):
- interface_analysis.json, interface_bsa.json, domain_geometry.json
- integrated_workflow_results.csv
- multi_workflow_analysis.json, comprehensive_multi_workflow_report.json
