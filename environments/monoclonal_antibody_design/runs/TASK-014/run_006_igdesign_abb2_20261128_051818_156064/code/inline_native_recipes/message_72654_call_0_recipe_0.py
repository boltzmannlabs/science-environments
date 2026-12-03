from sci_tools import terminal
import shutil,os,hashlib,json
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
P=os.path.dirname(N)
for f in ["hcdr3_best100_samples.csv","hcdr123_best100_samples.csv"]:
    src=P+"/results/raw/"+f; dst=N+"/src/inputs/"+f
    shutil.copy2(src,dst)
    print(f,hashlib.sha256(open(src,'rb').read()).hexdigest()==hashlib.sha256(open(dst,'rb').read()).hexdigest())
p=N+"/src/code/armA_reselect.py";s=open(p).read().replace('PARENT = N.parent','PARENT = N / "src/inputs"')
open(p,"w").write(s)
print(terminal("cd %s && python3 src/code/armA_reselect.py"%N)["output"][:2000])
m={"phase":"alternatives_20261128T170632Z","lineage":"sequential new experiment from run_001_subagent_20261128T051639Z",
 "control_checks_sha256":hashlib.sha256(open(N+"/src/results/control_checks.json",'rb').read()).hexdigest(),
 "inputs":{}}
for root,dirs,files in os.walk(N+"/src/inputs"):
    for f in files:
        p2=os.path.join(root,f)
        if f=="phase_manifest.json": continue
        m["inputs"][os.path.relpath(p2,N)]=hashlib.sha256(open(p2,'rb').read()).hexdigest()
json.dump(m,open(N+"/src/inputs/phase_manifest.json","w"),indent=1)
print("manifest files",len(m["inputs"]))