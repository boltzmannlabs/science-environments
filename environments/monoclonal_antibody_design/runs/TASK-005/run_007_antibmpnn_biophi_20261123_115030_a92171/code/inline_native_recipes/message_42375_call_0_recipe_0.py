import subprocess
code = r'''
import sys, os, math, json
import numpy as np
from scipy.spatial import cKDTree
ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
src=open(ROOT+"/code/s05_interface_chem.py").read()
ns={}
head=src.split("def analyze(")[0]
exec(compile(head.replace('ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))','ROOT="%s"'%ROOT), "head", "exec"), ns)
pdb=ROOT+"/raw/arms/CTRL-REF_complex.pdb"
h=ns["build_with_H"](pdb)
atoms_h=ns["load"](h); atoms=ns["load"](pdb)
fv=[a for a in atoms if a["chain"] in "AB"]; ag=[a for a in atoms if a["chain"]=="C"]
fxyz=np.array([a["xyz"] for a in fv]); axyz=np.array([a["xyz"] for a in ag])
tf=cKDTree(fxyz); ta=cKDTree(axyz)
pairs35=tf.query_ball_tree(ta,3.5)
DONOR=ns["DONOR"]; ACCEPT=ns["ACCEPT"]
import collections as _c
hyd=_c.defaultdict(list)
for a in atoms_h:
    if a["name"].startswith("H"):
        hyd[(a["chain"],a["resnum"],a["resname"])].append(a)
n_don_acc=0; n_with_h=0; n_pass=0; examples=[]
for i,js in enumerate(pairs35):
    f=fv[i]
    for j in js:
        a=ag[j]
        for d,ac in ((f,a),(a,f)):
            if d["name"] in DONOR.get(d["resname"],set()) and ac["name"] in ACCEPT.get(ac["resname"],set()):
                n_don_acc+=1
                hs=[hh for hh in hyd.get((d["chain"],d["resnum"],d["resname"]),[]) if np.linalg.norm(hh["xyz"]-d["xyz"])<=1.3]
                if hs: n_with_h+=1
                for hh in hs:
                    hx=hh["xyz"]
                    v1=hx-d["xyz"]; v2=ac["xyz"]-hx
                    ang=math.degrees(math.acos(max(-1,min(1,np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2))))))
                    if ang>=120 and np.linalg.norm(hx-ac["xyz"])<=3.5:
                        n_pass+=1
                        if len(examples)<5: examples.append((d["chain"]+str(d["resnum"])+d["name"], ac["chain"]+str(ac["resnum"])+ac["name"], round(float(np.linalg.norm(d["xyz"]-ac["xyz"])),2), round(ang,1)))
print("don-acc pairs <=3.5A:",n_don_acc,"with attached H:",n_with_h,"angle+dist pass:",n_pass)
print("examples:",examples)
'''
open("/home/boltzmann10/.sci/cache/scratch/dbg_hbond.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/dbg_hbond.py"], capture_output=True, text=True)
print(r.stdout[-800:]); print("ERR", r.stderr[-600:])