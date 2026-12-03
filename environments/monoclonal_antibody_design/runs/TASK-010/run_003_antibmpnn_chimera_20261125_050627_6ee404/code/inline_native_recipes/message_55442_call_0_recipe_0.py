from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} schedule --max-local 1 --cpu 4 --ram-mb 2048 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 6
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state']) for x in d['changes']])"
{LED} validate --stage FINAL_package_and_benchmark_doc --evidence {ROOT}/work/final_evidence.json 2>&1
echo '=== check-complete ==='; {LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons']);print('results_sha',d['results_sha256'])"
""", timeout=60)
print(r["output"][:3000])
