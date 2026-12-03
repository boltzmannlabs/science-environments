from pathlib import Path
for name in ['reference_5BV7.pdb','task004_sample1_complex.pdb']:
 p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/structures')/name
 for chain in ['B','C']:
  aa={}
  for line in p.read_text().splitlines():
   if line.startswith('ATOM  ') and line[21]==chain and line[12:16].strip()=='CA':aa[int(line[22:26])]=line[17:20]
  print(name,chain,{k:aa.get(k) for k in [23,41,92,104,105,117,118,129]})
