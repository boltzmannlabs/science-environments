from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for task,old,new in [
('task_005_gal3bp_glycan_aware_interface_refinement','/results/task_005_gal3bp_glycan_aware_interface_refinement','/results/task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy'),
('task_003_pd1_framework_guided_cdr_design','/results/task_003_pd1_framework_guided_cdr_design/evidence','/results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence')]:
 for p in (base/'src'/task).rglob('*'):
  if p.is_file() and p.suffix in {'.py','.sh','.md','.json'}:
   try: txt=p.read_text()
   except: continue
   if old in txt:
    p.write_text(txt.replace(old,new))
print('code path normalization complete')