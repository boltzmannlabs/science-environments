import subprocess
code = r'''
import os, math, numpy as np
from scipy.spatial import cKDTree
ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
src=open(ROOT+"/code/s05_interface_chem.py").read()
ns={}; head=src.split("def analyze(")[0]
exec(compile(head.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))','ROOT="%s"'%ROOT), "head", "exec"), ns)
pdb=ROOT+"/raw/arms/CTRL-REF_complex.pdb"
h=ns["build_with_H"](pdb); atoms_h=ns["load"](h); atoms=ns["load"](pdb)
fv=[a for a in atoms if a["chain"] in "AB"]; ag=[a for a in atoms if a["chain"]=="C"]
fxyz=np.array([a["xyz"] for a in fv]); axyz=np.array([a["xyz"] for a in ag])
tf=cKDTree(fxyz); ta=cKDTree(axyz)
# ALL polar heavy atoms (side chain + backbone N/O) within 3.5 A
POLAR_DON = {"N","NE","NH1","NH2","NZ","ND2","NE2","ND1","NE1","OG","OG1","OH","SG"}
POLAR_ACC = {"O","OD1","OD2","OE1","OE2","OG","OG1","OH","ND1","NE2","SD"}
pairs35=tf.query_ball_tree(ta,3.5)
print("pairs<=3.5:",sum(len(j) for j in pairs35))
cnt_sidechain=0; cnt_bb=0; closest=[]
for i,js in enumerate(pairs35):
    f=fv[i]
    for j in js:
        a=ag[j]
        fp = f["name"] in POLAR_DON or f["name"] in POLAR_ACC
        ap = a["name"] in POLAR_DON or a["name"] in POLAR_ACC
        if fp and ap:
            d=float(np.linalg.norm(f["xyz"]-a["xyz"]))
            if f["name"] in ("N","O") or a["name"] in ("N","O"): cnt_bb+=1
            else: cnt_sidechain+=1
            if len(closest)<12: closest.append((f["chain"]+str(f["resnum"])+f["resname"]+":"+f["name"], "C"+str(a["resnum"])+a["resname"]+":"+a["name"], round(d,2)))
print("polar-polar pairs<=3.5 (sidechain):",cnt_sidechain,"(backbone-involved):",cnt_bb)
for c in closest: print(c)
'''
open("/home/boltzmann10/.sci/cache/scratch/dbg_polar.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/dbg_polar.py"], capture_output=True, text=True)
print(r.stdout[-1500:]); print("ERR", r.stderr[-400:])