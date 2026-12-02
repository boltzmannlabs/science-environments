from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev=json.load(open(f"{NR}/work/st1_evidence.json"));ev["artifacts"][0]={"path":f"{NR}/runs/generation/candidates.json","sha256":sha(f"{NR}/runs/generation/candidates.json")}
json.dump(ev,open(f"{NR}/work/st1_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST1_generate --evidence {NR}/work/st1_evidence.json 2>&1",timeout=30);print("ST1:",r["output"][:400])
r=terminal(f"""
{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""", timeout=60);print(r["output"][:1500])
