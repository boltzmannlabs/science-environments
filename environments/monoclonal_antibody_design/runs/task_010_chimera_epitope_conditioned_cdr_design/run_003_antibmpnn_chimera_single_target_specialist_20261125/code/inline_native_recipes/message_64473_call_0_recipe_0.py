from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(f"{NR}/plan_single_target_v1.json"));defs={e['id']:e for e in plan['endpoints']}
p=f"{NR}/work/verified_inputs.json"
eps=[]
for eid in ("EP_INPUT_IDENTITY","CTRL_FREEZE"):
    e=dict(defs[eid]);e["status"]="computed";e["value"]={"evidence":"work/verified_inputs.json","source_record":"4g6j_H_L_A"};
    e["evidence_path"]="work/verified_inputs.json";eps.append(e)
ev={"stage":"ST0_inputs_verify","outcome":"success","summary":"All seven pinned hashes verified/restored; IMGT HCDR3 mask = indices 96-106 (ARDLRTGPFDY, 11 aa) in evaluator-only custody; native truth withheld from generator.",
    "artifacts":[{"path":p,"sha256":sha(p)}],"endpoints":eps}
json.dump(ev,open(f"{NR}/work/st0_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST0_inputs_verify --evidence {NR}/work/st0_evidence.json 2>&1",timeout=30);print(r["output"][:600])
# schedule ST1 generation (GPU)
r=terminal(f"""
{LED} schedule --max-local 1 --cpu 6 --ram-mb 6144 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 10
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""", timeout=60)
print(r["output"][:1500])
