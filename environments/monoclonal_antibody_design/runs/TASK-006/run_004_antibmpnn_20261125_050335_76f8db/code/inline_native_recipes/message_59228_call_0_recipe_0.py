from sci_tools import terminal
cmd = """
echo "=== full sa-2-77779270 receipt keys ===";
python3 -c "import json;d=json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-2-77779270.json'));print(sorted(d.keys()))";
echo "=== receipt task/result excerpts ===";
python3 - <<'PY'
import json
d=json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-2-77779270.json'))
for k in ['task','assignment','result','output','summary','final','payload','messages']:
    v=d.get(k)
    if v: print(k, str(v)[:900])
PY
echo "=== benchmark record finding ids ===";
python3 -c "import json;d=json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/records/benchmark-analyst.json'));print([f['finding_id'] for f in d['findings']]);print('artifacts',d.get('artifacts'))";
"""
out=terminal(cmd,timeout=60)
print(out["output"][:6000])
