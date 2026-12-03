from pathlib import Path
import shutil
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
copy_sets={
 ('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2'): ['all_candidates.csv','all_designs.fa','task003_cdrh3_designed.json','task003_boltz2_confidence.json'],
 ('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow'): ['all_candidates.csv','all_designs.fa','task004_aar.json','developability_cdr_gen.json','antibmpnn_aar.json','interface_contacts.json','task004_struct_metrics.json'],
}
for (task,run),names in copy_sets.items():
    root=base/'results'/task/run
    raw=root/'evidence/raw'; raw.mkdir(parents=True,exist_ok=True)
    for name in names:
        src=root/'evidence'/name
        if src.exists() and not (raw/name).exists(): shutil.copy2(src,raw/name)
    (raw/'README.md').write_text('''# Raw evidence\n\nThis directory retains raw or unnormalized scientific outputs used to build the normalized candidate and metrics tables. The files are copied without scientific recomputation; normalized records remain in the run root.\n''')
print('raw directories completed')