from sci_tools import terminal
import json,hashlib,os
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
P=json.load(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/alternatives_20261128T170632Z/task14/prior-bundle-manifest.json"))
print("=== prior bundle verification ===")
for f in P["files"]:
    d=open(f["path"],'rb').read(); h=hashlib.sha256(d).hexdigest()
    print(os.path.basename(f["path"]), "MATCH" if h==f["sha256"] and len(d)==f["bytes"] else "DRIFT", h[:16])
N=R+"/alternatives_20261128T170632Z"
for d in ["configs","src","src/code","src/inputs","src/inputs/execution_records","src/logs","results","results/fxi_results","results/raw","results/structures","research","review","execution"]:
    os.makedirs(N+"/"+d,exist_ok=True)
print("\nphase root created:",N)
print("\n=== current results summary ===")
for f in ["results/scrmsd_abb3_local.json","results/aar_metrics.json","results/panel.json","results/qc_results.json"]:
    d=json.load(open(R+"/"+f)); print(f, "keys",list(d.keys())[:8])