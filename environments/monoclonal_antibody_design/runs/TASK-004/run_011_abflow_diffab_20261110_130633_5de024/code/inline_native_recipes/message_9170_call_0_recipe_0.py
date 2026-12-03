from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks=['task_002_pdl1_epitope_targeted_scfv_design','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement']
for t in tasks:
 print('\n'+t)
 for side in ['src','results']:
  root=base/side/t
  for p in root.rglob('*'):
   if not p.is_file() or 'legacy_flat' in p.parts or 'raw' in p.parts or p.name.endswith('_snapshot.csv'): continue
   if p.suffix not in {'.md','.json','.yaml','.yml','.csv','.py','.sh'}: continue
   text=p.read_text(errors='ignore')
   bad=[]
   for needle in ['results/task002_','results/task003_','results/task004_','results/task005_','src/outputs/','results/task_002_pdl1_epitope_targeted_scfv_design/candidates.csv','results/task_003_pd1_framework_guided_cdr_design/candidates.csv','results/task_004_lcat_reference_fab_cdrh3_reconstruction/candidates.csv','results/task_005_gal3bp_glycan_aware_interface_refinement/candidates.csv']:
    if needle in text:bad.append(needle)
   if bad:print(side,p.relative_to(root),bad)
