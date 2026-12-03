import json, numpy as np
from pathlib import Path
RUN = Path("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local")
ip = RUN/"inputs/correction_v2/data/interim/cleaned_complexes/trem2_ref_scFv_T009_v2.pdb"
def ca(p):
    d = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip()=="CA":
            d[(ln[21], int(ln[22:26]))] = np.array([float(ln[30:38]),float(ln[38:46]),float(ln[46:54])])
    return d
ref = ca(ip)
Hdes = set(range(28,36))|set(range(53,61))|set(range(99,113))
Ldes = set(range(27,33))|set(range(50,53))|set(range(89,98))
def fw_keys(cas):
    return sorted(k for k in cas if k[0]!="A" and not (k[0]=="H" and k[1] in Hdes) and not (k[0]=="L" and k[1] in Ldes))
def kabsch_rmsd(P, Q):
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, Wt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ Wt)); D = np.diag([1,1,d])
    R = V @ D @ Wt
    return float(np.sqrt(((Pc @ R - Qc)**2).sum() / len(P)))
rep = json.loads((RUN/"outputs/correction_v2/generation_report.json").read_text())
out = {}
for s in rep["samples"]:
    cas = ca(Path(s["pdb_path"]))
    # per-chain framework internal CA-CA (coordinate-free)
    def consec_int(ch):
        nums = sorted(r for (c,r) in cas if c==ch)
        return [float(np.linalg.norm(cas[(ch,b)]-cas[(ch,a)])) for a,b in zip(nums,nums[1:]) if b-a==1 and not (a in (Hdes if ch=="H" else Ldes) or b in (Hdes if ch=="H" else Ldes))]
    hfw, lfw, aag = consec_int("H"), consec_int("L"), None
    nums = sorted(r for (c,r) in cas if c=="A")
    aag = [float(np.linalg.norm(cas[("A",b)]-cas[("A",a)])) for a,b in zip(nums,nums[1:]) if b-a==1]
    # frame-independent framework RMSD per chain
    hk = [k for k in fw_keys(cas) if k[0]=="H"]; lk = [k for k in fw_keys(cas) if k[0]=="L"]; ak = sorted(k for k in cas if k[0]=="A")
    hR = kabsch_rmsd(np.array([cas[k] for k in hk]), np.array([ref[k] for k in hk]))
    lR = kabsch_rmsd(np.array([cas[k] for k in lk]), np.array([ref[k] for k in lk]))
    aR = kabsch_rmsd(np.array([cas[k] for k in ak]), np.array([ref[k] for k in ak]))
    bad = lambda ds: sum(1 for d in ds if not (2.5<=d<=4.5))
    out[s["sample_index"]] = dict(seed=s["seed"],
        H_fw_internal=f"{min(hfw):.2f}-{max(hfw):.2f} bad={bad(hfw)}/{len(hfw)}",
        L_fw_internal=f"{min(lfw):.2f}-{max(lfw):.2f} bad={bad(lfw)}/{len(lfw)}",
        A_internal=f"{min(aag):.2f}-{max(aag):.2f} bad={bad(aag)}/{len(aag)}",
        H_fw_rmsd_postSuperposition=round(hR,2), L_fw_rmsd=round(lR,2), A_rmsd=round(aR,2))
print(json.dumps(out, indent=1))
# input baseline for framework internals
def consec_ref(ch, des):
    nums = sorted(r for (c,r) in ref if c==ch)
    return [float(np.linalg.norm(ref[(ch,b)]-ref[(ch,a)])) for a,b in zip(nums,nums[1:]) if b-a==1 and not (a in des or b in des)]
h0, l0 = consec_ref("H", Hdes), consec_ref("L", Ldes)
nums = sorted(r for (c,r) in ref if c=="A")
a0 = [float(np.linalg.norm(ref[("A",b)]-ref[("A",a)])) for a,b in zip(nums,nums[1:]) if b-a==1]
print(f"input baseline internal CA-CA: H-fw {min(h0):.2f}-{max(h0):.2f} (n={len(h0)}), L-fw {min(l0):.2f}-{max(l0):.2f} (n={len(l0)}), A {min(a0):.2f}-{max(a0):.2f} (n={len(a0)})")
