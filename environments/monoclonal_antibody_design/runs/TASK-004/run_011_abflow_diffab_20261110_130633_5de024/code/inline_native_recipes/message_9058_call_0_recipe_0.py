from pathlib import Path
import json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for side in ['src','results']:
 print('\n',side)
 for t in ['task_002_pdl1_epitope_targeted_scfv_design','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement']:
  root=base/side/t
  runs=[]
  for p in root.iterdir() if root.exists() else []:
   if p.is_dir() and (p.name.startswith('2026') or 'historical' in p.name or p.name.startswith('legacy')): runs.append(p.name)
  print(t, 'runs=',runs)
  for run in runs:
   v=root/run/'evidence'/'validation.json'
   if not v.exists(): v=root/run/'validation.json'
   print(' ',run,'validation=',v.exists())
   if v.exists():
    try:
     d=json.loads(v.read_text()); print('   status',d.get('validation_status'),d.get('status'),d.get('checks',{}))
    except Exception as e: print('   parse error',e)
