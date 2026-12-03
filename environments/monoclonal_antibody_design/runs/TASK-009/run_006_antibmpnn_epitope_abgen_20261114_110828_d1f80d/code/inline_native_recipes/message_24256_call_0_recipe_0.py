import json, io, zipfile
import numpy as np
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
# CDR pLDDT definitions (original stage5b): H 28-35/53-60/99-112 (123-num); L 27-32/50-52/89-97 (107-num)
# plddt array order: antigen 0-125, scFv 126-370 (= SM+H123+link15+L107)
def cdridx():
    idx = []
    # scFv offset 126; H residues 1-123 -> 126+0..122 ; L residues 1-107 -> 126+123+15 .. +106
    Hc = 126; Lc = 126 + 123 + 15
    for r in list(range(28,36))+list(range(53,61))+list(range(99,113)): idx.append(Hc + r - 1)
    for r in list(range(27,33))+list(range(50,53))+list(range(89,98)): idx.append(Lc + r - 1)
    return idx
CI = cdridx()
def contacts5A(pdb_text):
    heavy = {}
    for ln in pdb_text.splitlines():
        if ln.startswith("ATOM") and ln[12:16].strip() not in ("N","CA","C","O") and ln[76:78].strip() != "H":
            ch = ln[21]
            if ch not in heavy: heavy[ch] = []
            heavy[ch].append((float(ln[30:38]),float(ln[38:46]),float(ln[46:54])))
    A = np.array(heavy["A"]); B = np.array(heavy["B"])
    d = np.linalg.norm(A[:,None,:]-B[None,:,:],axis=-1)
    return int((d<=5.0).sum())
out = {}
for cand in ("s1_cand13","s2_cand13","s3_cand36"):
    z = zipfile.ZipFile(sorted(RES.glob(f"{cand}_zip_path_*.zip"))[0])
    pdb = z.read("boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb").decode()
    conf = json.loads(z.read("boltz_outputs/boltz_results_1/predictions/1/confidence_1_model_0.json"))
    pl = np.load(io.BytesIO(z.read("boltz_outputs/boltz_results_1/predictions/1/plddt_1_model_0.npz")))["plddt"]
    out[cand] = dict(
        iptm=round(conf["iptm"],4), ptm=round(conf["ptm"],4),
        complex_plddt=round(float(conf["complex_plddt"]),4) if "complex_plddt" in conf else None,
        complex_pde=round(float(conf["complex_pde"]),4) if "complex_pde" in conf else None,
        cdr_plddt_mean=round(float(np.mean(pl[CI])),4),
        contacts_5A=contacts5A(pdb))
    print(cand, json.dumps(out[cand]))
out["reference_control"] = dict(iptm=0.8987, ptm=0.9316, complex_plddt=0.9424, complex_pde=0.3989,
    note="reference control from run_001 matched evaluation (same protocol)")
(RES/"metrics_native_definitions.json").write_text(json.dumps(out, indent=1))
print("saved")
