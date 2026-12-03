from sci_tools import terminal, read_file
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
# inspect candidate table: any duplicate IDs / parent entry with antibmpnn id?
cmd = f"""
python3 - <<'PY'
import json
from collections import Counter
t=json.load(open('{run}/evaluation/candidates/candidate_table.json'))
ids=[c['candidate_id'] for c in t['candidates']]
print('total',len(ids),'unique',len(set(ids)))
dups=[k for k,v in Counter(ids).items() if v>1]
print('dups',dups)
for c in t['candidates']:
  if c['candidate_id']=='antibmpnn_11': print('antibmpnn_11 branch:',c['branch'])
for c in t['candidates']:
  if c['branch']=='parent_control': print('parent control:',c['candidate_id'])
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:2000])
