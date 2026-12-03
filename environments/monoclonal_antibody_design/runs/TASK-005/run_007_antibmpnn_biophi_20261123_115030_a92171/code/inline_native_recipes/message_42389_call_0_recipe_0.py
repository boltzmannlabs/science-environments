import subprocess
code = r'''
import os, math, numpy as np
from scipy.spatial import cKDTree
ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
src=open(ROOT+"/code/s05_interface_chem.py").read()
ns={}; head=src.split("def analyze(")[0]
exec(compile(head.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))','ROOT="%s"'%ROOT), "head", "exec"), ns)
load=ns["load"]
for arm in ["CTRL-MUT1","CTRL-REF"]:
    atoms=load(ROOT+f"/raw/arms/{arm}_complex.pdb")
    # D58 on chain A; K169 (mature) on chain C
    d58=[a for a in atoms if a["chain"]=="A" and a["resnum"]==58]
    k169=[a for a in atoms if a["chain"]=="C" and a["resnum"]==169]
    print(arm, "A58 resname:", d58[0]["resname"] if d58 else None, "atoms:", [a["name"] for a in d58])
    print(arm, "C169 resname:", k169[0]["resname"] if k169 else None, "NZ at:", [a["name"] for a in k169 if a["name"]=="NZ"])
    if d58 and k169:
        for od in [a for a in d58 if a["name"] in ("OD1","OD2")]:
            for nz in [a for a in k169 if a["name"]=="NZ"]:
                print(f"  {od['name']} -- NZ dist: {np.linalg.norm(od['xyz']-nz['xyz']):.2f} A")
    # any acid-base pair <= 5 A across interface
    fv=[a for a in atoms if a["chain"] in "AB"]; ag=[a for a in atoms if a["chain"]=="C"]
    ACID={("ASP","OD1"),("ASP","OD2"),("GLU","OE1"),("GLU","OE2")}
    BASE={("LYS","NZ"),("ARG","NH1"),("ARG","NH2"),("ARG","NE"),("HIS","ND1"),("HIS","NE2")}
    tf=cKDTree(np.array([a["xyz"] for a in fv])); ta=cKDTree(np.array([a["xyz"] for a in ag]))
    pairs=tf.query_ball_tree(ta,5.0)
    found=[]
    for i,js in enumerate(pairs):
        f=fv[i]
        for j in js:
            a=ag[j]
            for x,y in ((f,a),(a,f)):
                if (x["resname"],x["name"]) in ACID and (y["resname"],y["name"]) in BASE:
                    found.append((x["chain"]+str(x["resnum"])+x["resname"]+":"+x["name"], y["chain"]+str(y["resnum"])+y["resname"]+":"+y["name"], round(float(np.linalg.norm(x["xyz"]-y["xyz"])),2)))
    print(arm, "acid-base pairs <=5A:", found[:8])
'''
open("/home/boltzmann10/.sci/cache/scratch/dbg_sb.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/dbg_sb.py"], capture_output=True, text=True)
print(r.stdout[-1200:]); print("ERR", r.stderr[-400:])