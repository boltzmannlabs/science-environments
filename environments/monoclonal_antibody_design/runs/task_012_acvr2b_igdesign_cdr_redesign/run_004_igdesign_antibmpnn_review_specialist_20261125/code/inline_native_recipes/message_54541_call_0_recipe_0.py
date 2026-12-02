from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
r=terminal(f"grep -n 'def artifact\\|declared_outputs' {LED}; echo ====; sed -n '150,185p' {LED}; echo ==== STATUS_HEAD; python3 {LED} --root /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign status | python3 -c 'import sys,json; d=json.load(sys.stdin); print(\"plan\",d[\"plan_sha256\"]); print(\"results\",d[\"completion\"][\"results_sha256\"]); print(\"reviews\",d[\"reviews\"])'")
print(r["output"][:7000])
