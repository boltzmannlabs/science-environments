from sci_tools import terminal
import json, glob, os
# Inspect the 4 named receipts + find bridge receipt
cmd = """
echo "=== receipt lineage fields ===";
for id in sa-0-69012e35 sa-1-d9983214 sa-0-d0434145 sa-0-c8dae6c1; do
  echo "--- $id ---";
  python3 -c "import json;d=json.load(open('/home/boltzmann10/.sci/subagent-runs/$id.json'));print(json.dumps({k:d.get(k) for k in ['run_id','worker','specialist','status','root_run_id','parent_run_id','parent_session_id','session_id','parent_native_run_id']},indent=2))";
done
echo "=== find research_20261124_bridge receipt ===";
grep -rl 'research_20261124_bridge' /home/boltzmann10/.sci/subagent-runs/*.json 2>/dev/null | head -20;
echo "=== all task006-related receipts ===";
grep -rl 'task_006_vhh_ha_rsv' /home/boltzmann10/.sci/subagent-runs/*.json 2>/dev/null | head -40;
"""
out=terminal(cmd,timeout=60)
print(out["output"][:7000])
