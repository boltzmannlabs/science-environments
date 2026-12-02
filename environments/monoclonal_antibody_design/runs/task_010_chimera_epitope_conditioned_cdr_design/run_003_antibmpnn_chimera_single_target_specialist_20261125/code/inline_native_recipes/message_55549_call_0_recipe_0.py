from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
echo '=== FINAL check-complete ==='
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'])"
echo '=== GPU lock holders (should be empty) ==='
fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -3 || true
echo '=== remaining boltz procs ==='
ps aux | grep -c '[b]oltz predict'
echo '=== deliverable files ==='
wc -l {ROOT}/chimera_cdr_results/*
echo '=== review record ==='
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([(r['worker'],r['run_id'],r.get('verdict')) for r in d['reviews']])"
""", timeout=30)
print(r["output"][:3000])
