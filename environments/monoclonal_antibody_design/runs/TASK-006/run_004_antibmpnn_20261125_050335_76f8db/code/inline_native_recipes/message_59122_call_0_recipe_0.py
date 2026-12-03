from sci_tools import terminal
cmd = """
echo "=== key receipts lineage ===";
for id in sa-0-cecec58c sa-0-c78386d9 sa-2-77779270 sa-0-01e7dabf sa-0-b3311c3b sa-0-ea07211d; do
 echo "--- $id ---";
 python3 -c "import json;d=json.load(open('/home/boltzmann10/.sci/subagent-runs/$id.json'));print(json.dumps({k:d.get(k) for k in ['run_id','specialist','status','root_run_id','parent_run_id','parent_session_id','session_id','root_session_id']},indent=2))" 2>&1 | head -20;
done
echo "=== controller.py routing/closure funcs ===";
grep -n 'def routing\|def closure\|known_session\|def families\|def native' /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py | head -40;
"""
out=terminal(cmd,timeout=60)
print(out["output"][:6000])
