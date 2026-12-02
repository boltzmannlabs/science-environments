from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
echo "=== shortlist ===";
column -s, -t {run}/bundle/shortlist.csv 2>/dev/null | head -12 || head -12 {run}/bundle/shortlist.csv;
echo "=== check no-contact distribution by branch ===";
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('{run}/bundle/specificity_predictions.csv')))
from collections import Counter
print('status x branch',Counter((r['decoy_status'],r['branch']) for r in rows))
print('intended favored', Counter((r['classification'],r['campaign']) for r in rows))
PY
echo "=== verify framework validity of antibmpnn ===";
python3 - <<'PY'
import json
from Bio.SeqUtils import seq1
t=json.load(open('{run}/evaluation/candidates/candidate_table.json'))
par=t['parent_sequence']
fr=set([*range(1,26),*range(36,55),*range(61,102),*range(118,128)])
for c in t['candidates']:
  if c['branch']=='antibmpnn_frozen_backbone':
    bad=[p for p in sorted(fr) if c['sequence'][p-1]!=par[p-1]]
    print(c['candidate_id'],'framework_mismatch',len(bad),'valid',c['valid'])
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:5000])
