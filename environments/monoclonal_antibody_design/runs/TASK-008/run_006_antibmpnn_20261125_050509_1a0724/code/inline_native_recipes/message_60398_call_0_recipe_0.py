from pathlib import Path
import json
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
m=json.load(open(OUT/'missing_endpoint_metrics.json'))
for cid in m:
    print(cid,'clash=',m[cid]['interface']['full_target_heavy_atom_clash_count_lt1.5A'])
