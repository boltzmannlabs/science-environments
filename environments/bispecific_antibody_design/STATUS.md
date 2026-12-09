# Bispecific Antibody Design Status

The environment provides **20** bispecific antibody design tasks and their literature-derived computational benchmarks, organized by task. **Current maturity: Executed/partial runs for tasks 001–005; specification complete for tasks 006–020.**

| Area | Available contents |
|---|---|
| Tasks | 20 definitions covering tandem VHH/scFv, arm optimization, CH1–Cκ & VH–VL pairing, cLC, CH3 platforms, CrossMab, DVD-Ig/CODV-Ig, TCEs, biparatopic clustering, ternary kinetics, asymmetric developability, purification, DAF and cytokine-agonist geometry |
| Benchmarks | 20 source-linked reference definitions and 26 published numerical records in `published_metrics.csv` (tasks 001–005) |
| Configuration | Task/run profiles for executed runs (tasks 001–005); per-task scaffolding for tasks 006–020 |
| Scientific runs | Recorded executions for tasks 001–005 (task_002 partial); 0 runs yet for tasks 006–020 |
| Results | Task/run reports, candidate files, metrics, structures and provenance for tasks 001–005; tasks 006–020 pending execution |
| Source and automation | Reusable implementation (`src/`) and shared scripts (`scripts/`) with `CODE_CATALOG.csv`; run-specific code under `runs/` |
| Validation | Automated structural validator (`tests/validate_environment.py`) |
| Documentation | Environment structure, specification, task catalogue and model/tool guidance |

Task status summary:

| Task | Status | Notes |
|---|---|---|
| `task_001_tnf_il23_tandem_vhh_design` | completed (static) | Boltz-2 panel + interface analysis; no MD |
| `task_002_tnf_il6r_tandem_scfv_optimization` | **partial** | Design inventory + Boltz-2 + interface analysis done; NVT equilibration failed (LINCS); no trajectory/RMSD/MM-GBSA; benchmark comparison NOT_COMPARABLE |
| `task_003_egfr_met_arm_optimization` | completed | StaB-ddG panel + Boltz-2 + Boltzmann scan; benchmark comparison produced |
| `task_004_egfr_il12_il23_chain_pairing` | completed (static) | Boltz-2 pairing states; no experimental labels |
| `task_005_fc_heterodimer_design` | completed (static) | Fc heterodimer models; structural comparison to source |
| `task_006_common_light_chain_vh_vl_pairing_design` | specified | Benchmark reference defined; awaiting execution |
| `task_007_electrostatic_steering_and_azymetric_ch3_comparison` | specified | Benchmark reference defined; awaiting execution |
| `task_008_crossmab_domain_crossover_structural_integrity` | specified | Benchmark reference defined; awaiting execution |
| `task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance` | specified | Benchmark reference defined; awaiting execution |
| `task_010_tce_cd3_affinity_attenuation_and_crs_window` | specified | Benchmark reference defined; awaiting execution |
| `task_011_tce_2plus1_format_synapse_geometry_optimization` | specified | Benchmark reference defined; awaiting execution |
| `task_012_her2_biparatopic_zanidatamab_trans_clustering` | specified | Benchmark reference defined; awaiting execution |
| `task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab` | specified | Benchmark reference defined; awaiting execution |
| `task_014_bispecific_asymmetric_developability_aggregation_viscosity` | specified | Benchmark reference defined; awaiting execution |
| `task_015_asymmetric_pi_and_protein_a_purification_engineering` | specified | Benchmark reference defined; awaiting execution |
| `task_016_orthogonal_fab_vh_vl_interface_design` | specified | Benchmark reference defined; awaiting execution |
| `task_017_two_in_one_dual_acting_fab_cdr_codesign` | specified | Benchmark reference defined; awaiting execution |
| `task_018_four_chain_ten_species_boltzmann_assembly_prediction` | specified | Benchmark reference defined; awaiting execution |
| `task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry` | specified | Benchmark reference defined; awaiting execution |
| `task_020_codv_trispecific_tce_conditional_cd28_costimulation` | specified | Benchmark reference defined; awaiting execution |

Follow the [task](tasks/README.md), [configuration](config/README.md), [run](runs/README.md), [result](results/README.md) and [benchmark](benchmark/README.md) folders to review the intended workflow. Published reference values remain separate from newly calculated results.
