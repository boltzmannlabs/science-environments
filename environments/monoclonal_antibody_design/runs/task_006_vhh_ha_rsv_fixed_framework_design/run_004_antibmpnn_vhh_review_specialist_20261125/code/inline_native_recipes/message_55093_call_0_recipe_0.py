from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
python3 - <<'PY'
import csv
rows=list(csv.DictReader(open('{run}/evaluation/native/prodigy_results.csv')))
for r in rows:
  if r['candidate_id']=='parent_3eakA': print(r['campaign'],r['role'],r['dg_kcal_per_mol'],r['status'])
PY
echo "=== manifest parent entries ===";
python3 - <<'PY'
import json
m=json.load(open('{run}/evaluation/candidates/complex_manifest.json'))
for x in m:
  if x['candidate_id']=='parent_3eakA': print(x['campaign'],x['on_target'],x['decoy'])
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:2000])
