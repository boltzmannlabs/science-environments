import json
from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
ip = RUN/"inputs/correction_v2/data/interim/cleaned_complexes/trem2_ref_scFv_T009_v2.pdb"
Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113)); Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
def resmap(p):
    m={}; seen=set()
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
            k=(ln[21],int(ln[22:26]))
            if k in seen: continue
            seen.add(k); m[k]=ln[17:20].strip()
    return m
ref = resmap(ip)
rep = json.loads((RUN/"outputs/correction_v2/generation_report.json").read_text())
for s in rep["samples"]:
    m = resmap(Path(s["pdb_path"]))
    errs=[]
    for (ch,rn),name in m.items():
        des = (ch=="H" and rn in Hdes) or (ch=="L" and rn in Ldes)
        if des and name!="UNK": errs.append((ch,rn,"design-not-UNK",name))
        if not des and ch!="A" and name=="UNK": errs.append((ch,rn,"framework-UNK"))
        if not des and ch!="A" and ref.get((ch,rn))!=name: errs.append((ch,rn,"framework-changed",name,ref.get((ch,rn))))
        if ch=="A" and ref.get((ch,rn))!=name: errs.append((ch,rn,"antigen-changed",name,ref.get((ch,rn))))
    print(f"sample {s['sample_index']}: mask-enforcement errors = {len(errs)}", errs[:5])
