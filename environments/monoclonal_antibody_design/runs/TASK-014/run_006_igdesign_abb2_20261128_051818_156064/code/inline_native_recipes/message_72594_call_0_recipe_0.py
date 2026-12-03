from sci_tools import terminal
import json,hashlib,os,shutil,subprocess
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# scout fix
p=N+"/research/import_antibody-tool-scout-v2.json"; d=json.load(open(p))
for i,x in enumerate(d["findings"]):
    if not x.get("finding_id"): x["finding_id"]=f"scout-{i+1}"
    if not x.get("claim"): x["claim"]=json.dumps(x)[:400]
json.dump(d,open(p,"w"),indent=1)
r=subprocess.run(["python3",L,"--root",N,"import-return","--file",p],capture_output=True,text=True)
print("scout",r.returncode,r.stdout[:150],r.stderr[:100])
# reviewer: copy external file into phase root and repoint
p=N+"/research/import_monoclonal-evidence-reviewer-v2.json"; d=json.load(open(p))
os.makedirs(N+"/research/evidence",exist_ok=True)
newarts=[]
for a in d["artifacts"]:
    orig=a["path"]
    if orig.startswith(N): newarts.append({"path":os.path.relpath(orig,N),"sha256":a["sha256"]})
    elif os.path.isfile(orig):
        dst=N+"/research/evidence/"+os.path.basename(orig)
        if not os.path.exists(dst): shutil.copy2(orig,dst)
        newarts.append({"path":os.path.relpath(dst,N),"sha256":hashlib.sha256(open(dst,'rb').read()).hexdigest()})
d["artifacts"]=newarts
json.dump(d,open(p,"w"),indent=1)
r=subprocess.run(["python3",L,"--root",N,"import-return","--file",p],capture_output=True,text=True)
print("reviewer",r.returncode,r.stdout[:150],r.stderr[:100])
st=json.loads(terminal("python3 %s --root %s status"%(L,N))["output"])
print("total findings",len(st["findings"]),"undecided",len([f for f in st["findings"] if f["decision"] is None]))