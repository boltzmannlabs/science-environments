from sci_tools import terminal
import json, hashlib, sqlite3
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3")
sp=json.loads(db.execute("select spec from stages where id='ST4_bundle_fix'").fetchone()[0])
sp["cwd"]=NR
sp["inputs"]=[{"path":f"{NR}/work/verified_inputs.json","sha256":sha(f"{NR}/work/verified_inputs.json"),"role":"verified_inputs"}]
db.execute("update stages set spec=? where id='ST4_bundle_fix'",(json.dumps(sp),));db.commit()
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:600])
r=terminal(f"""
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""",timeout=40);print(r["output"][:600])
