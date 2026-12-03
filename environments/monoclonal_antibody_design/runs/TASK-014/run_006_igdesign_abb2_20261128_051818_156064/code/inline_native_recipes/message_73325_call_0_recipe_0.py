from sci_tools import terminal
import json,hashlib,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
N=R+"/alternatives_20261128T170632Z"
M=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/prior-bundle-manifest.json"))
print("ORIGINAL BUNDLE INTEGRITY:")
for f in M["files"]:
    h=hashlib.sha256(open(f["path"],'rb').read()).hexdigest()
    print(" ",os.path.basename(f["path"]),"OK" if h==f["sha256"] else "DRIFT")
print("\nPHASE v2 BUNDLE:")
for f in sorted(os.listdir(N+"/results/fxi_results_v2")):
    p=N+"/results/fxi_results_v2/"+f
    print(" ",f,os.path.getsize(p),hashlib.sha256(open(p,'rb').read()).hexdigest()[:16])
print("\nPHASE_COMPLETE exists",os.path.exists(N+"/PHASE_COMPLETE.json"))
print("ledger roots:",os.path.exists(N+"/.execution/ledger.sqlite3"),"archived:",os.path.exists(N+"/.execution_superseded_pre_abb2/ledger.sqlite3"))
print(terminal("python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root %s check-complete"%N)["output"].strip())