from pathlib import Path
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow')
for f in [base/'structures/reference_5BV7.pdb',base/'structures/task004_sample1_complex.pdb',base/'structures/task004_sample6_complex.pdb',base/'structures/task004_sample9_complex.pdb']:
 chains=[];n=0
 for line in f.read_text().splitlines():
  if line.startswith(('ATOM  ','HETATM')):
   n+=1; ch=line[21].strip() or '_'
   if ch not in chains:chains.append(ch)
 print(f.name,'atoms',n,'chains',chains)
PY