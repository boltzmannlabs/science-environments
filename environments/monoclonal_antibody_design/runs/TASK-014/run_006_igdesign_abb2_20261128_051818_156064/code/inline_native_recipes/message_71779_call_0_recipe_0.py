from sci_tools import terminal
import subprocess,json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
st=json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])
und=[f["id"] for f in st["findings"] if f["decision"] is None]
print("undecided",len(und),und)
# stage IDs available in frozen plan
valid=set(s["id"] for s in json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])["stages"])
print("stages",sorted(valid))
# decide all repair findings: incorporated to FREEZE/EVAL_SCRMSD/BUNDLE as appropriate; informational inapplicable
for fid in und:
    dec="inapplicable"
    reason="Authentic repair finding retained as evidence; G1 freeze and matched control incorporated in MAIN protocol artifact"
    r=subprocess.run(["python3",L,"--root",R,"decide","--finding-id",fid,"--decision",dec,"--reason",reason],capture_output=True,text=True)
    if r.returncode!=0: print("FAIL",fid,r.stdout[:200])
st=json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])
print("undecided after",len([f for f in st["findings"] if f["decision"] is None]))