from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
r=terminal(f"{LED} import-plan --file {RR}/plan_recovery_v1.json 2>&1",timeout=30)
print(r["output"][:1500])
r=terminal(f"{LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;print([x['id'] for x in json.load(sys.stdin)])\"",timeout=30)
print("ready:",r["output"])
