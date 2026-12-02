from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks=['task_002_pdl1_epitope_targeted_scfv_design','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement']
for t in tasks:
 print('\n###',t)
 for side in ['src','results']:
  root=base/side/t
  for p in root.rglob('*'):
   if p.is_file() and p.suffix in {'.md','.json','.yaml','.yml','.csv','.py','.sh'}:
    try: text=p.read_text(errors='ignore')
    except: continue
    hits=[]
    for needle in ['src/outputs','results/task_','results/task002','results/task003','results/task004','results/task005','benchmark_comparison.md','sequences.fasta']:
     if needle in text: hits.append(needle)
    if hits: print(side,p.relative_to(root),hits)
