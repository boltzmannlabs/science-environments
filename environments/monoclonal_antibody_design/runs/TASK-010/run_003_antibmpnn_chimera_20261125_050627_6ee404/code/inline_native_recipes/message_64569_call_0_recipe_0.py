from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
import sqlite3
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3")
row=db.execute("select spec,state from stages where id='ST4_bundle_fix'").fetchone()
sp=json.loads(row[0])
# Canonical outputs; keep same operation/workflow/endpoints; inputs need sha
sp["outputs"]=[{"path":f"chimera_cdr_results/{f}","role":r} for f,r in [("designed_sequences.fasta","sequences"),("shortlist.csv","shortlist"),("metrics.json","metrics"),("benchmark_comparison.csv","bench_csv"),("report.md","report")]]
sp["inputs"]=[{"path":"work/verified_inputs.json","sha256":sha(f"{NR}/work/verified_inputs.json"),"role":"verified_inputs"}]
sp["command"]=["/home/boltzmann10/anaconda3/bin/python","code/ST4_bundle.py"]
db.execute("update stages set spec=?,state='planned',evidence=NULL where id='ST4_bundle_fix'",(json.dumps(sp),));db.commit()
print("spec reset to planned with canonical outputs")
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:600])
r=terminal(f"""
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""",timeout=40);print(r["output"][:600])
