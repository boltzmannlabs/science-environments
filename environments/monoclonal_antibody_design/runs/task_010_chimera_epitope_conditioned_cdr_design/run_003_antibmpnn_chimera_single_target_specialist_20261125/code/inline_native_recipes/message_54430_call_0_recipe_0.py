from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"{LED} inspect --help 2>&1; echo ===; {LED} inspect 2>&1 | head -40", timeout=30)
print(r["output"][:3000])
