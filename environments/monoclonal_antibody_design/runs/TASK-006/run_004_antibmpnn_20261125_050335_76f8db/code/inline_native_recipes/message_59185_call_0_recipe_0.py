from sci_tools import terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
cmd=f"""
echo "=== ledger return row for research_20261124_bridge ===";
sqlite3 -header -column {root}/.execution/ledger.sqlite3 "SELECT run_id,worker,phase,substr(payload,1,400) FROM returns WHERE run_id='research_20261124_bridge';";
echo "=== all ledger returns ===";
sqlite3 -header -column {root}/.execution/ledger.sqlite3 "SELECT run_id,worker,phase FROM returns ORDER BY run_id;";
echo "=== benchmark-analyst record native_run_id ===";
python3 -c "import json;d=json.load(open('{root}/research/records/benchmark-analyst.json'));print(json.dumps({{k:d.get(k) for k in ['run_id','native_run_id','worker','parent_native_run_id']}},indent=2))";
echo "=== ledger.py supported subcommands again ===";
/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --help | head -20;
"""
out=terminal(cmd,timeout=60)
print(out["output"][:6000])
