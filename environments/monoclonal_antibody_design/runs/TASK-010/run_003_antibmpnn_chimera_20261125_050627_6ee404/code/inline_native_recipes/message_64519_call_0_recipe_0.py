from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(f"{NR}/plan_single_target_v1.json"));defs={e['id']:e for e in plan['endpoints']}
e=dict(defs['EP_PROSPECTIVE_RANK']);e.update({"status":"computed","value":{"K":16,"seeds":[42,123,7],"candidate_set_sha256":json.load(open(f'{NR}/runs/freeze/independence_test_v2.json'))['candidate_set_sha256']},"evidence_path":"runs/freeze/frozen_shortlist_v2.json"})
ev={"stage":"ST2_freeze_rank_v2","outcome":"success","summary":"Prospective rank frozen before any evaluator scoring using generator-intrinsic AntiBMPNN score with generation-order ties; independence test confirms no native-reference read by generation code; 16 candidates hash-frozen.",
    "artifacts":[{"path":f"{NR}/runs/freeze/frozen_shortlist_v2.json","sha256":sha(f"{NR}/runs/freeze/frozen_shortlist_v2.json")},
                 {"path":f"{NR}/runs/freeze/independence_test_v2.json","sha256":sha(f"{NR}/runs/freeze/independence_test_v2.json")}],"endpoints":[e]}
json.dump(ev,open(f"{NR}/work/st2_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST2_freeze_rank_v2 --evidence {NR}/work/st2_evidence.json 2>&1",timeout=30);print("ST2:",r["output"][:400])
r=terminal(f"""
{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 15
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""", timeout=90);print(r["output"][:1800])
