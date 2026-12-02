from sci_tools import terminal
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
r = terminal(f"echo '=== DECIDE HELP ==='; python3 {LED} decide --help; echo '=== IMPORT-RETURN HELP ==='; python3 {LED} import-return --help; echo '=== STATUS ==='; python3 {LED} --root {ROOT} status 2>&1 | head -120")
print(r["output"][:14000])
