import subprocess, json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
for cmd in (["check-complete"],["status"]):
    p=subprocess.run(["python3",LED,"--root",ROOT]+cmd,capture_output=True,text=True)
    if cmd[0]=="check-complete":
        print("check-complete:",p.stdout.strip())
    else:
        d=json.loads(p.stdout)
        from collections import Counter
        print("findings:",Counter(f["decision"] for f in d["findings"]))
        print("active stages:",Counter(s["state"] for s in d["stages"] if s["superseded_by"] is None))
        print("reviews:",[(r.get("verdict"),r.get("native_run_id")) for r in d["reviews"]])
        print("workers:",d["worker_coverage"])
