import json, zipfile
import numpy as np
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
def interface_stats_strict(text, cutoff=5.0):
    a, b = [], []
    for ln in text.splitlines():
        if ln.startswith("ATOM"):
            rec = (float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
            (a if ln[21]=="A" else b).append(rec)
    A, B = np.array(a), np.array(b)
    d2 = ((A[:,None,:]-B[None,:,:])**2).sum(-1)
    return int((d2 < cutoff*cutoff).sum())
out = {}
for cand in ("s1_cand13","s2_cand13","s3_cand36"):
    z = zipfile.ZipFile(sorted(RES.glob(f"{cand}_zip_path_*.zip"))[0])
    pdb = z.read("boltz_outputs/boltz_results_1/predictions/1/1_model_0.pdb").decode()
    n = interface_stats_strict(pdb)
    out[cand] = n
    print(cand, "all-heavy-atom (incl backbone) strict <5.0 A:", n)
print("root reference: 704/824/343")
# update metrics_native_definitions.json preserving erratum
m = json.loads((RES/"metrics_native_definitions.json").read_text())
for cand in out:
    m[cand]["contacts_5A_erratum"] = m[cand]["contacts_5A"]
    m[cand]["contacts_5A_erratum_note"] = "sidechain-only (N/CA/C/O excluded), <=5.0 A — mislabeled; preserved as erratum"
    m[cand]["contacts_5A"] = out[cand]
m["definitions_contacts_5A"] = "ALL heavy atoms incl backbone (all ATOM records), strict <5.0 A, per-atom pair count (original task009 definition, task009_r1_v2_bundle.py interface_stats)"
(RES/"metrics_native_definitions.json").write_text(json.dumps(m, indent=1) + "\n")
print("metrics_native_definitions.json updated")
