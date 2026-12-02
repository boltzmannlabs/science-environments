from sci_tools import terminal,patch
import shutil,hashlib,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
P=os.path.dirname(N)
for f in ["results/panel.json","inputs/fv_osocimab.pdb"]:
    src=P+"/"+f; dst=N+"/src/inputs/"+os.path.basename(f)
    os.makedirs(os.path.dirname(dst),exist_ok=True); shutil.copy2(src,dst)
    print(f,hashlib.sha256(open(src,'rb').read()).hexdigest()==hashlib.sha256(open(dst,'rb').read()).hexdigest())
p=N+"/src/code/control_checks.py"
s=open(p).read().replace('Path(__file__).resolve().parents[2] / "results/panel.json"','Path(__file__).resolve().parents[1] / "inputs/panel.json"').replace('Path(__file__).resolve().parents[2] / "inputs/fv_osocimab.pdb"','Path(__file__).resolve().parents[1] / "inputs/fv_osocimab.pdb"')
open(p,"w").write(s)
o=terminal("cd %s && python3 src/code/control_checks.py"%N)
print(o["output"][:3000],o.get("stderr","")[:1000])