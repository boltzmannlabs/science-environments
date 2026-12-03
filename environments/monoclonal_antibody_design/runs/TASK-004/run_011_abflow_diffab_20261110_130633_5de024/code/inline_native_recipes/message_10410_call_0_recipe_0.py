from pathlib import Path
import json
p=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/current_candidates_abflow_summary.json')
rows=[]
for x in json.loads('['+','.join([line for line in p.read_text().splitlines() if line.strip()])+']'):
 x['pdb']=Path(x['mod_pdb']).stem.replace('_complex','');rows.append(x)
p.write_text('\n'.join(json.dumps(x) for x in rows)+'\n');print(rows)
