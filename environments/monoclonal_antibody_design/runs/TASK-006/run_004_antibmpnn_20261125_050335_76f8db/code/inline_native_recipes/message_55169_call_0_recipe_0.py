from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
cmd = f"""
python3 - <<'PY'
import json,csv,statistics
m=json.load(open('{run}/bundle/metrics.json'))
print('CONTROLS',m['controls'])
for camp in ('HA','RSV'):
  print('===',camp,'===')
  d=m['distributions'][camp]
  for k,v in d.items(): print(k,v)
PY
"""
out = terminal(cmd, timeout=60)
print(out["output"][:5000])
