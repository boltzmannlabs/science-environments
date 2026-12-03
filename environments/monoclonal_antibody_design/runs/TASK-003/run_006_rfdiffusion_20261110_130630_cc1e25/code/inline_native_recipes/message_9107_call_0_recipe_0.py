from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# task2 README canonical path
p=base/'src/task_002_pdl1_epitope_targeted_scfv_design/README.md'; txt=p.read_text().replace('results/task_002_pdl1_epitope_targeted_scfv_design/`','results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/`'); p.write_text(txt)
# task3 code/provenance/execution references to historical run
for rel in ['src/task_003_pd1_framework_guided_cdr_design/code/stage0_prepare_framework_pd1.py','src/task_003_pd1_framework_guided_cdr_design/sources/provenance.md','src/task_003_pd1_framework_guided_cdr_design/runs/20261110_pd1_framework_stage0_pending/provenance.json','src/task_003_pd1_framework_guided_cdr_design/runs/20261110_pd1_framework_stage0_pending/execution.md']:
 p=base/rel; txt=p.read_text()
 txt=txt.replace('results/task_003_pd1_framework_guided_cdr_design/evidence/', 'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/')
 txt=txt.replace('results/task_003_pd1_framework_guided_cdr_design/`','results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/`')
 p.write_text(txt)
# task4 execution links
p=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/20261111_lcat_cdrh3_multworkflow/execution.md'; txt=p.read_text().replace('../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/','../../../../results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/'); p.write_text(txt)
p=base/'src/task_004_lcat_reference_fab_cdrh3_reconstruction/README.md'; txt=p.read_text().replace('results/task_004_lcat_reference_fab_cdrh3_reconstruction/README.md','results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/report.md'); p.write_text(txt)
# task5 source manifest legacy flat paths -> canonical run paths
p=base/'src/task_005_gal3bp_glycan_aware_interface_refinement/sources/source_manifest.json'; txt=p.read_text().replace('results/task_005_gal3bp_glycan_aware_interface_refinement/', 'results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/'); p.write_text(txt)
# task5 README legacy path points to canonical evidence legacy
p=base/'src/task_005_gal3bp_glycan_aware_interface_refinement/README.md'; txt=p.read_text().replace('Legacy flat results copy: `../../results/task_005_gal3bp_glycan_aware_interface_refinement/`','Legacy flat results preserved under `../../results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/legacy_flat/`'); p.write_text(txt)
print('stale task-local references updated')