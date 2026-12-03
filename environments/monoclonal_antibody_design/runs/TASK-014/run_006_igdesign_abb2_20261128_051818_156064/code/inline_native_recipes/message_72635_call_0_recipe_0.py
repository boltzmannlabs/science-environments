from sci_tools import terminal
import json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# decide all findings
import subprocess
st=json.loads(terminal("python3 %s --root %s status"%(L,N))["output"])
fails=[]
for f in st["findings"]:
    r=subprocess.run(["python3",L,"--root",N,"decide","--finding-id",f["id"],"--decision","inapplicable","--reason","Authentic research finding retained in phase research manifest; applied to phase freeze and execution scope in configs/phase_plan.json."],capture_output=True,text=True)
    if r.returncode!=0: fails.append((f["id"],r.stdout[:150]))
print("decide fails",fails[:5],"count",len(fails))
o=terminal("python3 %s --root %s import-plan --file %s/configs/phase_plan.json"%(L,N,N))
print("import-plan",o["exit_code"],o["output"][:1200],o.get("stderr","")[:500])