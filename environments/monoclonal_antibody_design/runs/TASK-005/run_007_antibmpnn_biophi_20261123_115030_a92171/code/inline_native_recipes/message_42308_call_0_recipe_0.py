import subprocess
code = r'''
import numpy as np, json
from scipy.spatial import cKDTree
from collections import defaultdict
AA3={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ROOT="/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
REF="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/inputs/gal3bp_w1_ref_complex/ref_rank1_clean.pdb"
def load(p):
    ch=defaultdict(lambda: defaultdict(dict))
    for l in open(p):
        if l.startswith("ATOM"):
            ch[l[21]][int(l[22:26])][l[12:16].strip()]=(l[17:20].strip(), np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])]))
    return ch
ref=load(REF)
E1=set([202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281])
man=json.load(open(ROOT+"/raw/arms/build_manifest.json"))
results={}
for arm in man["arms"]:
    c=load(f"{ROOT}/raw/arms/{arm}_complex.pdb")
    missing_cb=[(ch,rn,atoms["CA"][0]) for ch in "ABC" for rn,atoms in c[ch].items() if atoms["CA"][0]!="GLY" and "CB" not in atoms]
    seqA="".join(AA3[c["A"][i]["CA"][0]] for i in sorted(c["A"])); seqB="".join(AA3[c["B"][i]["CA"][0]] for i in sorted(c["B"]))
    refA="".join(AA3[ref["A"][i]["CA"][0]] for i in sorted(ref["A"])); refB="".join(AA3[ref["B"][i]["CA"][0]] for i in sorted(ref["B"]))
    masks={"A":[(26,34),(52,59),(98,112)],"B":[(27,32),(50,52),(89,97)]}
    fw=[]
    for ch,rs,s in (("A",refA,seqA),("B",refB,seqB)):
        for i,(a,b) in enumerate(zip(rs,s),1):
            if a!=b and not any(lo<=i<=hi for lo,hi in masks[ch]): fw.append((ch,i,a,b))
    fv=np.array([xyz for ch in "AB" for rn in c[ch] for nm,(r3,xyz) in c[ch][rn].items()])
    ag=np.array([xyz for rn in c["C"] for nm,(r3,xyz) in c["C"][rn].items()])
    d,_=cKDTree(fv).query(ag); d2,_=cKDTree(ag).query(fv)
    severe=int((d2<2.0).sum())
    res_by_atom=[]
    idx=0; ifres=set()
    for rn in sorted(c["C"]):
        n=len(c["C"][rn]); 
        if d[idx:idx+n].min()<=5.0: ifres.add(rn)
        idx+=n
    e1_if=sorted(r for r in ifres if r in E1)
    rms=[np.linalg.norm(ref["C"][r][nm][1]-c["C"][r][nm][1]) for r in sorted(E1) for nm in ref["C"][r] if nm in c["C"].get(r,{})]
    results[arm]={"len":[len(seqA),len(seqB)],"missingCB":len(missing_cb),"fw_edits":fw,"severe":severe,"n_if_res":len(ifres),"E1_if":e1_if,"E1rmsd":round(float(np.sqrt(np.mean(np.square(rms)))),3)}
print(json.dumps(results,indent=0))
'''
open("/home/boltzmann10/.sci/cache/scratch/verify_all_arms.py","w").write(code)
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/verify_all_arms.py"], capture_output=True, text=True)
print(r.stdout[:3000]); print("ERR", r.stderr[-400:])