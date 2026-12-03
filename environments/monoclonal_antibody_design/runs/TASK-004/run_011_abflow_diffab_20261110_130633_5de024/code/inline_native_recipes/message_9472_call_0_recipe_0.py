from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
for rootname in ['benchmark/monoclonal_antibody_design','tasks/monoclonal_antibody_design']:
 root=base/rootname
 print('\n###',rootname)
 for p in sorted(root.glob('task_00[2-5]*')):
  print(p.relative_to(base))
