from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY = "/home/boltzmann10/anaconda3/bin/python"
LDG = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

out = terminal(f'{PY} {LDG} --root {root} status', timeout=60)
print("STATUS:", out["output"][:2500])
print()
# db row counts
out = terminal(f'''sqlite3 {root}/.execution/ledger.sqlite3 "SELECT 'stages',count(*) FROM stages UNION ALL SELECT 'returns',count(*) FROM returns UNION ALL SELECT 'findings',count(*) FROM findings UNION ALL SELECT 'jobs',count(*) FROM jobs UNION ALL SELECT 'events',count(*) FROM events;"''', timeout=30)
print("COUNTS:", out["output"])
