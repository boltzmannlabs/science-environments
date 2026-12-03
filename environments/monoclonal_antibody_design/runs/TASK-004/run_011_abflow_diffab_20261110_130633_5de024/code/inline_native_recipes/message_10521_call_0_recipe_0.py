from pathlib import Path
import json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design');r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'
p=r/'evidence/abflow_rabd_reproduction.json';d=json.loads(p.read_text());rms=json.loads((r/'evidence/current_candidates_abflow_cdrh3_rmsd.json').read_text())['results'];rm={x['candidate_id']:x for x in rms}
for cid,x in rm.items():d['current_task004_candidates'][cid].update(x)
p.write_text(json.dumps(d,indent=2)+'\n');print('updated reproduction evidence')