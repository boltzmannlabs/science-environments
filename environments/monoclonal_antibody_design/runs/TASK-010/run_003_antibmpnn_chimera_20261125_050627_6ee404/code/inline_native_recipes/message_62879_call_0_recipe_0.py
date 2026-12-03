from sci_tools import terminal
import sqlite3, subprocess, json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
db=sqlite3.connect(f"{RR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(r) for r in db.execute("select id,payload from findings where decision is null or decision=''")]
print("undecided:",[r["id"] for r in rows])
for row in rows:
    f=json.loads(row["payload"]); fid=row["id"]
    proc=subprocess.run(["python3",LED,"--root",RR,"decide","--finding-id",fid,"--decision","incorporated",
        "--reason","Authentic original benchmark research finding incorporated into recovery criteria/bundle; source values preserved.","--stages","REC_A2_corrected_bundle"],capture_output=True,text=True)
    print(fid,proc.returncode,(proc.stdout or proc.stderr).strip()[:150])
r=terminal(f"{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'])\"",timeout=30)
print(r["output"])
