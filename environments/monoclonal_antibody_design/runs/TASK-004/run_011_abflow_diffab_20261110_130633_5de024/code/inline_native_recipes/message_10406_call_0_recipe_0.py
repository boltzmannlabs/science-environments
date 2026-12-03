from pathlib import Path
import json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
ref=r/'structures/reference_5BV7.pdb'
models=[r/'structures/task004_sample1_complex.pdb',r/'structures/task004_sample6_complex.pdb',r/'structures/task004_sample9_complex.pdb']
out=r/'evidence/current_candidates_abflow_summary.json'
rows=[]
for p in models:
 rows.append({'mod_pdb':str(p),'ref_pdb':str(ref),'H':'C','L':'B','A':['A'],'cdr_type':'H3','pmetric':None})
out.write_text('\n'.join(json.dumps(x) for x in rows)+'\n')
print(out)
