from pathlib import Path
import json,csv
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for t,r in {'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}.items():
 d=base/'results'/t/r
 v=json.load((d/'evidence/validation.json').open())
 print(t, v['validation_status'], v.get('issues',[]), 'gap_report', (d/'evidence/benchmark_gap_report.md').exists())
print('global', (base/'results/ALL_TASKS_MISSING_METRICS_BENCHMARK_REPORT.md').exists())