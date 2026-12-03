from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
echo '=== reconcile after wait ==='
sleep 8
{LED} reconcile 2>&1 | head -3
{LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print([x['id'] for x in json.load(sys.stdin)])"
""", timeout=60)
print(r["output"][:3000])
