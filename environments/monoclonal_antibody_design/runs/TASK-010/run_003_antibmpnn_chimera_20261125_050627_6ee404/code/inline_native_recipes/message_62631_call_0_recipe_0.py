from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md"
r=terminal(f"""
{LED} init --task-id task_010_chimera_epitope_conditioned_cdr_design --task-file {TASK} --required-output chimera_cdr_results/ 2>&1
echo '=== init status ==='; {LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'])"
""", timeout=30)
print(r["output"][:2000])
