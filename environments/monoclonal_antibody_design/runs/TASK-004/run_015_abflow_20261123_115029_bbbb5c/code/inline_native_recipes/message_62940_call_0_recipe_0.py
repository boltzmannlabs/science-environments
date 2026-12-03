# Geometry check reveals collapsed bonds (CA-CA min 0.07 A) — same CSP fold pathology, but sidechains DO appear (10-11 residues).
# Per reviewer rev.tr4.01, this geometric distinctness gate must EXCLUDE collapsed candidates, not pass them.
# Check anchor spacing and whether the collapse is localized to the H3 interior; quantify per candidate.
import json, glob, numpy as np, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
mods=[p for p in sorted(glob.glob(R+'/runs/s8_fullatom_candidates/5bv7_csp_h3_*.pdb')) if '_original' not in p]
def cas(p):
    d={}
    for l in open(p):
        if l.startswith('ATOM') and l[21]=='C' and l[12:16].strip()=='CA' and l[22:27].strip() in H3:
            d[l[22:27].strip()]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
    return np.array([d[k] for k in H3])
rows=[]
for p in mods:
    c=cas(p); steps=np.linalg.norm(np.diff(c,axis=0),axis=1)
    n_bad=int((steps<2.5).sum()); n_verybad=int((steps<1.0).sum())
    rows.append((os.path.basename(p),round(float(steps.min()),2),round(float(steps.max()),2),n_bad,n_verybad))
for r in rows: print(r)
print()
print('candidates with ZERO bonds <2.5A:',sum(1 for r in rows if r[3]==0),'/32')
