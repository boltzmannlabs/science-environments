from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
echo '=== ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print([x['id'] for x in json.load(sys.stdin)])"
echo '=== try validate W2_S3 v2 directly with existing evidence ==='
{LED} validate --stage W2_S3_convert_evaluate_v2 --evidence {ROOT}/runs_w2/eval_v2/w2s3_evidence.json 2>&1
""", timeout=30)
print(r["output"][:2000])
