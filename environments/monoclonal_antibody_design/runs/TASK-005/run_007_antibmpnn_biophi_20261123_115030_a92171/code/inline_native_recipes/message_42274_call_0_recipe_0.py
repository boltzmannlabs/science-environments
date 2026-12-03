import subprocess
code = r'''
import numpy as np
from scipy.spatial import cKDTree
from collections import defaultdict
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
REF="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
def load(p):
    ch=defaultdict(lambda: defaultdict(dict))
    for l in open(p):
        if l.startswith("ATOM"):
            ch[l[21]][int(l[22:26])][l[12:16].strip()]=(l[17:20].strip(), np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]))
    return ch
ref=load(REF)
E1=[202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281]
for arm in ["PILOT-REF","PILOT-MUT1","G3BP-F1-02"]:
    c=load(f"/home/boltzmann10/.sci/cache/scratch/pilot_arms/{arm}_complex.pdb")
    # chain lengths, full side chains: every residue should have >= N,CA,C,O and CB (except GLY)
    missing_cb=[]
    for chname in "ABC":
        for rn,atoms in c[chname].items():
            rn3=atoms["CA"][0]
            if rn3!="GLY" and "CB" not in atoms: missing_cb.append((chname,rn,rn3))
    # sequences of A,B
    seqA="".join(AA3[c["A"][i]["CA"][0]] for i in sorted(c["A"])); seqB="".join(AA3[c["B"][i]["CA"][0]] for i in sorted(c["B"]))
    # framework check vs ref
    refA="".join(AA3[ref["A"][i]["CA"][0]] for i in sorted(ref["A"])); refB="".join(AA3[ref["B"][i]["CA"][0]] for i in sorted(ref["B"]))
    masks={"A":[(26,34),(52,59),(98,112)],"B":[(27,32),(50,52),(89,97)]}
    fw_edits=[]
    for ch,ref_s,s in (("A",refA,seqA),("B",refB,seqB)):
        for i,(a,b) in enumerate(zip(ref_s,s),1):
            if a!=b and not any(lo<=i<=hi for lo,hi in masks[ch]): fw_edits.append((ch,i,a,b))
    # interface: Fv heavy atoms vs antigen
    fv=np.array([xyz for ch in "AB" for rn in c[ch] for nm,(r3,xyz) in c[ch][rn].items()])
    agc={rn:np.array([xyz for nm,(r3,xyz) in c["C"][rn].items()]) for rn in c["C"]}
    ag_all=np.array([x for rn in agc for x in agc[rn]])
    d,_=cKDTree(fv).query(ag_all)
    ag_res=list(agc); idx=0; ifres=set()
    for rn in ag_res:
        n=len(agc[rn]); 
        if d[idx:idx+n].min()<=5.0: ifres.add(rn)
        idx+=n
    e1_if=sorted(r for r in ifres if r in E1)
    # severe clashes <2A between Fv and antigen
    d2,_=cKDTree(ag_all).query(fv); severe=int((d2<2.0).sum())
    # E1 heavy atom RMSD vs reference (antigen chain C should be nearly unchanged)
    rms=[]
    for r in E1:
        for nm in ref["C"][r]:
            if nm in c["C"][r]: rms.append(np.linalg.norm(ref["C"][r][nm][1]-c["C"][r][nm][1]))
    # antibody backbone RMSD vs ref
    bb=[]
    for ch in "AB":
        for rn in ref[ch]:
            for nm in ("N","CA","C"):
                bb.append(np.linalg.norm(ref[ch][rn][nm][1]-c[ch][rn][nm][1]))
    print(arm, "lenA",len(seqA),"lenB",len(seqB),"missingCB",len(missing_cb),"fw_edits",fw_edits,"antigen_if_res",len(ifres),"E1_if_res",e1_if,"severe<2A",severe,"E1_rmsd_vs_ref %.2f"%np.sqrt(np.mean(np.square(rms))),"AbBB_rmsd %.2f"%np.sqrt(np.mean(np.square(bb))))
'''
open("/home/boltzmann10/.sci/cache/scratch/verify_arms.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/verify_arms.py"], capture_output=True, text=True)
print(r.stdout); print("ERR", r.stderr[-600:])