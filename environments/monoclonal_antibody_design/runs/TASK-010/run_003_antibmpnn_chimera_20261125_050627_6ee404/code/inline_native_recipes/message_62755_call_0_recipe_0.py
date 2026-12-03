from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
# Schedule REC_A1
r=terminal(f"""
{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state']) for x in d['changes']])"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([(s['id'],s['state']) for s in d['stages']])"
""", timeout=60)
print(r["output"][:2000])
