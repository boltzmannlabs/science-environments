import json, numpy as np
from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
# input complex built from corrected feature
ip = RUN/"inputs/correction_v2/data/interim/cleaned_complexes/trem2_ref_scFv_T009_v2.pdb"
def ca(p):
    d = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
            d[(ln[21], int(ln[22:26]))] = np.array([float(ln[30:38]),float(ln[38:46]),float(ln[46:54])])
    return d
ref = ca(ip)
rep = json.loads((RUN/"outputs/correction_v2/generation_report.json").read_text())
print("input complex chains:", sorted(set(c for c,_ in ref)), "| H", sum(1 for c,_ in ref if c=='H'), "L", sum(1 for c,_ in ref if c=='L'), "A", sum(1 for c,_ in ref if c=='A'))
rows = []
for s in rep["samples"]:
    cas = ca(Path(s["pdb_path"]))
    # non-design residues = framework + antigen + (nothing else); design set from verified mask
    Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113))
    Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
    fixed_dev = []
    for (ch,rn) in cas:
        if ch=="A" or (ch=="H" and rn not in Hdes) or (ch=="L" and rn not in Ldes):
            if (ch,rn) in ref:
                fixed_dev.append(float(np.linalg.norm(cas[(ch,rn)]-ref[(ch,rn)])))
    d = np.array(fixed_dev)
    # design-region consecutive CA-CA
    def consec(ch, allowed=None):
        nums = sorted(r for (c,r) in cas if c==ch and (allowed is None or r in allowed))
        return [float(np.linalg.norm(cas[(ch,b)]-cas[(ch,a)])) for a,b in zip(nums,nums[1:]) if b-a==1]
    dh = consec("H", Hdes); dl = consec("L", Ldes)
    rows.append((s["sample_index"], s["seed"], len(fixed_dev), float(d.max()), len(dh)+len(dl),
                 float(np.min(dh+dl)) if dh+dl else None, float(np.max(dh+dl)) if dh+dl else None))
    print(f"sample {s['sample_index']} seed {s['seed']}: fixed-context residues={len(fixed_dev)} max|dev|={d.max():.3f}A "
          f"design CA-CA pairs={len(dh)+len(dl)} range={min(dh+dl):.2f}-{max(dh+dl):.2f}A")
# input baseline
for ch, allowed in (("H", set(range(28,36))|set(range(53,61))|set(range(99,113))), ("L", set(range(27,33))|set(range(50,53))|set(range(89,98)))):
    nums = sorted(r for (c,r) in ref if c==ch and r in allowed)
    ds = [float(np.linalg.norm(ref[(ch,b)]-ref[(ch,a)])) for a,b in zip(nums,nums[1:]) if b-a==1]
    print(f"input baseline {ch} design-region CA-CA: n={len(ds)} range {min(ds):.2f}-{max(ds):.2f}A")
