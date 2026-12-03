from sci_tools import terminal
import subprocess,json,os
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
D=R+"/research/repair_returns"
for f in sorted(os.listdir(D)):
    p=os.path.join(D,f)
    r=subprocess.run(["python3",L,"--root",R,"import-return","--file",p],capture_output=True,text=True)
    print(f,"rc",r.returncode,r.stdout[:200],r.stderr[:200])
st=json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])
print("total findings now",len(st["findings"]))
print("undecided",[f["id"] for f in st["findings"] if f["decision"] is None])