# Bispecific Antibody Design

Environment for bispecific antibody design, architecture optimization, chain pairing, ternary kinetics, receptor-clustering geometry, developability and computational evaluation.

```text
bispecific_antibody_design/
├── README.md
├── ENVIRONMENT_SPEC.md
├── STATUS.md
├── MODELS_AND_TOOLS.md
├── tasks/<task_id>/task.md
├── config/tasks/<task_id>/<run_id>.json
├── runs/<task_id>/<run_id>/
├── results/<task_id>/<run_id>/
├── src/
├── scripts/
├── skills/
├── benchmark/
│   ├── definitions/<task_id>/reference.md
│   ├── reference_data/published_metrics.csv
│   └── evaluation/<task_id>/<run_id>/
└── tests/
```

| Folder | Purpose |
|---|---|
| [tasks](tasks/README.md) | Scientific objectives, molecular inputs, constraints and required outputs (20 tasks) |
| [config](config/README.md) | Concise task/run profiles linked to resolved scientific settings |
| [runs](runs/README.md) | Execution metadata, input manifests, code, original settings and logs |
| [results](results/README.md) | Candidate sequences, structures, measurements, reports and provenance |
| [src](src/README.md) | Reusable scientific implementation |
| [scripts](scripts/README.md) | Shared preparation, execution and analysis utilities |
| [skills](skills/README.md) | Reusable agent instructions and supporting resources |
| [benchmark](benchmark/README.md) | Published computational references, source data and comparisons (20 definitions) |
| [tests](tests/README.md) | Environment validation and scientific tests (`validate_environment.py`) |

Use matching task/run IDs across configuration, execution records, results and evaluation. [ENVIRONMENT_SPEC.md](ENVIRONMENT_SPEC.md) defines the scientific contract, [STATUS.md](STATUS.md) records current coverage, and [MODELS_AND_TOOLS.md](MODELS_AND_TOOLS.md) describes method selection.

## Task Catalogue (20 Tasks)

| Task | Scientific assignment | Benchmark |
|---|---|---|
| [task_001_tnf_il23_tandem_vhh_design](tasks/task_001_tnf_il23_tandem_vhh_design/task.md) | TNF-α × IL-23 tandem VHH domain order and linker PMF | [Reference](benchmark/definitions/task_001_tnf_il23_tandem_vhh_design/reference.md) |
| [task_002_tnf_il6r_tandem_scfv_optimization](tasks/task_002_tnf_il6r_tandem_scfv_optimization/task.md) | TNF-α × IL-6R tandem scFv architecture and MD/MM-GBSA | [Reference](benchmark/definitions/task_002_tnf_il6r_tandem_scfv_optimization/reference.md) |
| [task_003_egfr_met_arm_optimization](tasks/task_003_egfr_met_arm_optimization/task.md) | EGFR × MET SEED EGFR-arm mutation-effect assessment | [Reference](benchmark/definitions/task_003_egfr_met_arm_optimization/reference.md) |
| [task_004_egfr_il12_il23_chain_pairing](tasks/task_004_egfr_il12_il23_chain_pairing/task.md) | EGFR × IL-12/IL-23 orthogonal CH1–Cκ chain pairing | [Reference](benchmark/definitions/task_004_egfr_il12_il23_chain_pairing/reference.md) |
| [task_005_fc_heterodimer_design](tasks/task_005_fc_heterodimer_design/task.md) | IgG1 Fc CH3 heterodimer structural specificity | [Reference](benchmark/definitions/task_005_fc_heterodimer_design/reference.md) |
| [task_006_common_light_chain_vh_vl_pairing_design](tasks/task_006_common_light_chain_vh_vl_pairing_design/task.md) | AI-guided common light chain (cLC) VH–VL pairing | [Reference](benchmark/definitions/task_006_common_light_chain_vh_vl_pairing_design/reference.md) |
| [task_007_electrostatic_steering_and_azymetric_ch3_comparison](tasks/task_007_electrostatic_steering_and_azymetric_ch3_comparison/task.md) | Cross-platform Fc CH3 heterodimerization (Electrostatic Steering vs. Azymetric ZW1 vs. DuoBody) | [Reference](benchmark/definitions/task_007_electrostatic_steering_and_azymetric_ch3_comparison/reference.md) |
| [task_008_crossmab_domain_crossover_structural_integrity](tasks/task_008_crossmab_domain_crossover_structural_integrity/task.md) | CrossMab (CH1–CL / VH–VL crossover) assembly fidelity & stability | [Reference](benchmark/definitions/task_008_crossmab_domain_crossover_structural_integrity/reference.md) |
| [task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance](tasks/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/task.md) | DVD-Ig / CODV-Ig / IgG-scFv linker length & inner-domain steric hindrance | [Reference](benchmark/definitions/task_009_dvd_ig_and_igg_scfv_inner_domain_steric_hindrance/reference.md) |
| [task_010_tce_cd3_affinity_attenuation_and_crs_window](tasks/task_010_tce_cd3_affinity_attenuation_and_crs_window/task.md) | T-cell engager (TCE) anti-CD3 arm affinity attenuation for CRS mitigation | [Reference](benchmark/definitions/task_010_tce_cd3_affinity_attenuation_and_crs_window/reference.md) |
| [task_011_tce_2plus1_format_synapse_geometry_optimization](tasks/task_011_tce_2plus1_format_synapse_geometry_optimization/task.md) | 2+1 TCE format (bivalent TAA × monovalent CD3) synapse geometry | [Reference](benchmark/definitions/task_011_tce_2plus1_format_synapse_geometry_optimization/reference.md) |
| [task_012_her2_biparatopic_zanidatamab_trans_clustering](tasks/task_012_her2_biparatopic_zanidatamab_trans_clustering/task.md) | HER2 biparatopic (Zanidatamab) trans-binding & receptor clustering | [Reference](benchmark/definitions/task_012_her2_biparatopic_zanidatamab_trans_clustering/reference.md) |
| [task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab](tasks/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/task.md) | Obligate bispecific ternary complex kinetics & hook-effect modeling (Emicizumab / IL-6R×IL-8R) | [Reference](benchmark/definitions/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/reference.md) |
| [task_014_bispecific_asymmetric_developability_aggregation_viscosity](tasks/task_014_bispecific_asymmetric_developability_aggregation_viscosity/task.md) | Asymmetric bsAb dipole-driven viscosity & aggregation screening | [Reference](benchmark/definitions/task_014_bispecific_asymmetric_developability_aggregation_viscosity/reference.md) |
| [task_015_asymmetric_pi_and_protein_a_purification_engineering](tasks/task_015_asymmetric_pi_and_protein_a_purification_engineering/task.md) | Asymmetric Fc Protein A ablation & pI purification engineering | [Reference](benchmark/definitions/task_015_asymmetric_pi_and_protein_a_purification_engineering/reference.md) |
| [task_016_orthogonal_fab_vh_vl_interface_design](tasks/task_016_orthogonal_fab_vh_vl_interface_design/task.md) | Orthogonal Fab VH–VL (+ CH1–CL) interface design (Lewis / Froning / Dillon) | [Reference](benchmark/definitions/task_016_orthogonal_fab_vh_vl_interface_design/reference.md) |
| [task_017_two_in_one_dual_acting_fab_cdr_codesign](tasks/task_017_two_in_one_dual_acting_fab_cdr_codesign/task.md) | Two-in-One / Dual-Acting Fab (DAF) HER2 + VEGF CDR co-design (bH1) | [Reference](benchmark/definitions/task_017_two_in_one_dual_acting_fab_cdr_codesign/reference.md) |
| [task_018_four_chain_ten_species_boltzmann_assembly_prediction](tasks/task_018_four_chain_ten_species_boltzmann_assembly_prediction/task.md) | Four-chain IgG (10-species) Boltzmann assembly prediction vs. LC-MS | [Reference](benchmark/definitions/task_018_four_chain_ten_species_boltzmann_assembly_prediction/reference.md) |
| [task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry](tasks/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/task.md) | Surrogate cytokine agonist bispecific/trispecific receptor dimerization geometry (IL-2R) | [Reference](benchmark/definitions/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/reference.md) |
| [task_020_codv_trispecific_tce_conditional_cd28_costimulation](tasks/task_020_codv_trispecific_tce_conditional_cd28_costimulation/task.md) | CODV-Ig trispecific TCE (TAA × CD3 × CD28) quaternary geometry & co-stimulation | [Reference](benchmark/definitions/task_020_codv_trispecific_tce_conditional_cd28_costimulation/reference.md) |

Follow the [contribution guide](../../CONTRIBUTING.md) for artifact naming and provenance.
