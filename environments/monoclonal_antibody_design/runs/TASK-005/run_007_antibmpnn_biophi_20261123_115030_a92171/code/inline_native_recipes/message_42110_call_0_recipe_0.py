import subprocess, textwrap
dbg = r'''
import sys, math, numpy as np
sys.argv=["x"]
exec(open("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s02_glycan_conformers.py").read().split("accepted = {}")[0])
# examine one site
site_m=51
r = resid[site_m]
cb, cg, nd2 = (r[a].coord.astype(float) for a in ('CB','CG','ND2'))
R, t = kabsch_map(np.array([tmpl_cb, tmpl_cg, tmpl_nd2]), np.array([cb, cg, nd2]))
print("R det", np.linalg.det(R))
# Apply transform properly: x' = R @ (x - pmean) + qmean
pmean = np.array([tmpl_cb, tmpl_cg, tmpl_nd2]).mean(0); qmean = np.array([cb, cg, nd2]).mean(0)
gxyz = (np.array([c for (_,_,c) in man5_atoms]) - pmean) @ R.T + qmean
# check where NAG1 C1 lands relative to host ND2
c1_idx = next(i for i,(rn,nm,_) in enumerate(man5_atoms) if rn==1 and nm=="C1")
print("C1-ND2 distance after graft:", np.linalg.norm(gxyz[c1_idx]-nd2))
# distances to protein
d,_ = prot_tree.query(gxyz)
print("min prot dist raw graft:", d.min(), "atoms<2.5:", int((d<2.5).sum()), "of", len(gxyz))
# host residue atoms
host_xyz = np.array([a.coord.astype(float) for a in heavy(r)])
dh,_ = cKDTree(host_xyz).query(gxyz)
print("host contacts <2.5:", int((dh<2.5).sum()))
# what are the offending atoms?
bad = np.where(d<2.5)[0]
for i in bad[:10]: print(man5_atoms[i][1], "d=",round(d[i],2), "dh=", round(dh[i],2))
'''
open("/home/boltzmann10/.sci/cache/scratch/dbg_s02.py","w").write(dbg)
r = subprocess.run(["/bin/bash","-c","cd /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/dbg_s02.py"], capture_output=True, text=True)
print(r.stdout[-1500:]); print("ERR", r.stderr[-1500:])