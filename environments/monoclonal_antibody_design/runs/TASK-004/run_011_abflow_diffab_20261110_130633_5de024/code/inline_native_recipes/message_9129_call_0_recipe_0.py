from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for t in ['task_002_pdl1_epitope_targeted_scfv_design','task_003_pd1_framework_guided_cdr_design','task_004_lcat_reference_fab_cdrh3_reconstruction','task_005_gal3bp_glycan_aware_interface_refinement']:
 p=base/'src'/t/'outputs'
 print(t, 'src/outputs exists=',p.exists(), 'files=',sum(x.is_file() for x in p.rglob('*')) if p.exists() else 0)
