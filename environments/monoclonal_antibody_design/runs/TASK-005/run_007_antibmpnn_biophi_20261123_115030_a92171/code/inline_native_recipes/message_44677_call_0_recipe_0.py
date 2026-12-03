import json, subprocess, sqlite3, hashlib
from pathlib import Path
import numpy as np
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# --- TC-01 validate via replacement (declared dir -> summary file) ---
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc01-predict'").fetchone()[0]); db.close()
spec["id"] = "e-tc01-predict-v2"
spec["outputs"] = [{"path":"raw/tc01/tc01_all_arms_summary.json"}, {"path":"raw/tc01/tc01_all_model_agreement.json"}]
(ROOT/"execution/e-tc01-predict-v2.json").write_text(json.dumps(spec, indent=1))

# --- model agreement (EP-STB-04): pairwise interface RMSD across 5 models per arm ---
code = r'''
import json, os, glob, sys
import numpy as np
from scipy.spatial import cKDTree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E1set = {202,209,236,238,239,241,242,246,274,275,276,277,278,279,280,281}
TEMPLATE_IF = set(range(274,356))

def load_models(arm):
    if arm == "CTRL-REF":
        base = os.path.join(ROOT, "raw", "tc01", "CTRL-REF_s1_v2")
    else:
        base = os.path.join(ROOT, "raw", "tc01", arm)
    sub = [s for s in glob.glob(os.path.join(base, "*", "*_colabmult1_*")) if os.path.isdir(s) and not s.endswith("_env") and not s.endswith("_pairgreedy")]
    sub = sorted(sub, key=len)[0]
    return sorted(glob.glob(os.path.join(sub, "*_unrelaxed_rank_*.pdb")))

def load(p):
    chains = {}
    for l in open(p):
        if l.startswith("ATOM"):
            chains.setdefault(l[21], {}).setdefault(int(l[22:26]), []).append((l[12:16].strip(), np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])])))
    return chains

def interface_atoms(chains):
    lens = {c: len(chains[c]) for c in chains}
    ag_c = max(lens, key=lens.get); ab_cs = [c for c in chains if c != ag_c]
    ab = np.array([x for c in ab_cs for r in sorted(chains[c]) for (n, x) in chains[c][r]])
    ag = np.array([x for r in sorted(chains[ag_c]) for (n, x) in chains[ag_c][r]])
    ag_res = [r for r in sorted(chains[ag_c]) for _ in chains[ag_c][r]]
    d, idx = cKDTree(ab).query(ag)
    if_mask = d <= 5.0
    ag_if = ag[if_mask]; ag_res_if = sorted({ag_res[i] for i in np.where(if_mask)[0]})
    ag_ca = np.array([chains[ag_c][r][0][1] for r in sorted(chains[ag_c]) if chains[ag_c][r][0][0] == "CA"] + [])
    ca = []
    for r in sorted(chains[ag_c]):
        for (n, x) in chains[ag_c][r]:
            if n == "CA": ca.append(x)
    return ab_cs, ag_c, ag_if, np.array(ca)

def kabsch_rmsd(P, Q):
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    Prot = (P - pc) @ R.T + qc
    return float(np.sqrt(np.mean(np.sum((Prot - Q) ** 2, axis=1)))), Prot

out = {"selection": "interface heavy atoms <=5 A of the rank-1 model's Fv-antigen contact set; Kabsch on antigen CA; label: MODEL AGREEMENT, NOT stability", "arms": {}}
for arm in ["CTRL-REF","CTRL-MUT1","G3BP-F1-02","G3BP-F1-15","G3BP-F1-33","G3BP-F1-34","G3BP-F1-37"]:
    pdbs = load_models(arm)
    models = [load(p) for p in pdbs]
    # common reference: rank-1 interface atoms by residue-key matching is fragile across numbering; use per-model atom counts of antigen + Fv with same input order -> identical atom counts (same sequences, no gaps in AFM output)
    base = models[0]
    lens = {c: len(base[c]) for c in base}
    ag_c = max(lens, key=lens.get); ab_cs = [c for c in base if c != ag_c]
    ab0 = np.array([x for c in ab_cs for r in sorted(base[c]) for (n, x) in base[c][r]])
    ag0 = np.array([x for r in sorted(base[ag_c]) for (n, x) in base[ag_c][r]])
    ag_res0 = [r for r in sorted(base[ag_c]) for _ in base[ag_c][r]]
    d, _ = cKDTree(ab0).query(ag0)
    if_idx = np.where(d <= 5.0)[0]
    ca_idx = [i for i, r in enumerate(ag_res0) for (n, x) in [base[ag_c][r][0]] if n == "CA"]
    ca_map = {}
    k = 0
    for i, r in enumerate(ag_res0):
        for (n, x) in base[ag_c][r]:
            if n == "CA": ca_map[k] = i
            k += 1
    ca_positions = sorted(ca_map.values())
    pairs = {}
    for i in range(len(models)):
        for j in range(i+1, len(models)):
            m1, m2 = models[i], models[j]
            ab1 = np.array([x for c in ab_cs for r in sorted(m1[c]) for (n, x) in m1[c][r]])
            ag1 = np.array([x for r in sorted(m1[ag_c]) for (n, x) in m1[ag_c][r]])
            ab2 = np.array([x for c in ab_cs for r in sorted(m2[c]) for (n, x) in m2[c][r]])
            ag2 = np.array([x for r in sorted(m2[ag_c]) for (n, x) in m2[ag_c][r]])
            if len(ag1) != len(ag0) or len(ab1) != len(ab0):
                pairs[f"{i+1}-{j+1}"] = None; continue
            ca1 = ag1[ca_positions]; ca2 = ag2[ca_positions]
            # Kabsch align antigen CA of model j onto model i
            pc, qc = ca1.mean(0), ca2.mean(0)
            H = (ca2 - qc).T @ (ca1 - pc)
            U, S, Vt = np.linalg.svd(H)
            dd = np.sign(np.linalg.det(Vt.T @ U.T))
            R = Vt.T @ np.diag([1, 1, dd]) @ U.T
            ag2r = (ag2 - qc) @ R.T + pc
            if1 = ag1[if_idx]; if2 = ag2r[if_idx]
            pairs[f"{i+1}-{j+1}"] = round(float(np.sqrt(np.mean(np.sum((if1 - if2) ** 2, axis=1)))), 2)
    vals = [v for v in pairs.values() if v is not None]
    out["arms"][arm] = {"n_models": len(models), "pairwise_interface_rmsd_A": pairs, "range_A": [min(vals), max(vals)] if vals else None, "mean_A": round(float(np.mean(vals)), 2) if vals else None}
json.dump(out, open(os.path.join(ROOT, "raw", "tc01", "tc01_all_model_agreement.json"), "w"), indent=1)
print(json.dumps({a: v["range_A"] for a, v in out["arms"].items()}))
'''
(ROOT/"code/s08_model_agreement.py").write_text(code)
r = subprocess.run(["/bin/bash","-c",f"cd {ROOT} && env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python code/s08_model_agreement.py"], capture_output=True, text=True, timeout=600)
print("model agreement EXIT", r.returncode, r.stdout.strip()[:400], r.stderr.strip()[:300])