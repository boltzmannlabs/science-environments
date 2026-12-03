from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
plan=json.load(open(f"{NR}/plan_single_target_v1.json"))
st4=[s for s in plan['stages'] if s['id']=='ST4_bundle'][0]
v=json.loads(json.dumps(st4));v['id']='ST4_bundle_v2'
v['parameters']={'task':'build single-case five-deliverable bundle (interface repair: hash string encoding)','outputs':['chimera_cdr_results/']}
json.dump(v,open(f"{NR}/plan_st4_v2.json","w"),indent=2)
r=terminal(f"{LED} replace-stage --stage ST4_bundle --file {NR}/plan_st4_v2.json --reason 'Interface failure: sha() used on a sequence string instead of encoding; corrected with hashlib.sha256(...encode()), same scientific operation.' 2>&1",timeout=30);print("replace:",r["output"][:300])
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:600])
