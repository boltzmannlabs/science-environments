from sci_tools import terminal
# find task7 ledger returns and any alias repair approach
cmd="""
echo "=== task7 ledger returns (run_id,worker) ===";
sqlite3 -header -column /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3 "SELECT run_id,worker,phase FROM returns ORDER BY run_id;" 2>/dev/null;
echo "=== search for research_20261124_bridge alias repairs elsewhere ===";
grep -rln 'research_20261124_bridge' /home/boltzmann10/MONOCLONAL_SUBAGENT /home/boltzmann10/new_agent_scienece_env/antibody_design 2>/dev/null | head -30;
echo "=== benchmark analyst receipt identity ===";
python3 -c "import json;d=json.load(open('/home/boltzmann10/.sci/subagent-runs/sa-2-77779270.json'));print(json.dumps({k:d.get(k) for k in ['run_id','specialist','status','task_id','input_sha256','output_sha256']},indent=2)[:1500])";
"""
out=terminal(cmd,timeout=120)
print(out["output"][:6000])
