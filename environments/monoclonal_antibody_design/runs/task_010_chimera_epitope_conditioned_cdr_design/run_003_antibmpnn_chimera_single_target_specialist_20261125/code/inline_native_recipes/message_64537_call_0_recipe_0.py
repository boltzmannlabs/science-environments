from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
r=terminal(f"{LED} replace-stage --stage ST4_bundle --file {NR}/plan_st4_v2.json --reason 'Interface failure: sha() called on sequence string; corrected with encode(); same scientific operation.' 2>&1",timeout=30);print("replace:",r["output"][:300])
r=terminal(f"""
{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
echo '=== bundle ==='; ls -la {NR}/chimera_cdr_results/
""", timeout=60);print(r["output"][:2000])
