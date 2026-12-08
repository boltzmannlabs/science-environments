#!/usr/bin/env python3
"""TASK-002 evaluation: per-design structural recovery and catalytic-site
measurements on the PLACER ensembles (substrate-bound + acyl-enzyme).

Inputs:  substrate_bound_50/*.pdb (50 models), acyl_50/*.pdb (50 models),
         reference = production backbone + repaired conformer geometry.
Outputs: evaluation_digest.json with per-ensemble distributions.
"""
import json, re, sys
from pathlib import Path
import numpy as np

BASE = Path(__file__).resolve().parents[1]
ENS = BASE / "ensemble_20261204T130000Z"
PROD = BASE / "production_20261204T081000Z"

def read_pdb(path):
    atoms = []
    for l in Path(path).read_text().splitlines():
        if l.startswith(("ATOM", "HETATM")):
            atoms.append({
                "rec": l[:6].strip(), "name": l[12:16].strip(), "resn": l[17:20].strip(),
                "chain": l[21], "resi": int(l[22:26]),
                "xyz": np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]),
            })
    return atoms

def find(atoms, chain, resn, resi, name=None):
    out = [a for a in atoms if a["chain"] == chain and a["resn"] == resn and a["resi"] == resi
           and (name is None or a["name"] == name)]
    return out[0] if out else None

def angle(a, b, c):
    v1, v2 = a - b, c - b
    return np.degrees(np.arccos(np.clip(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)), -1, 1)))

def kabsch_rmsd(P, Q):
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, Wt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ Wt))
    D = np.diag([1, 1, d])
    U = V @ D @ Wt
    return np.sqrt(np.mean(np.sum((Pc @ U - Qc) ** 2, axis=1)))

def catalytic_metrics(atoms):
    """Catalytic geometry: alpha_cat (N-CA-C-BB angle at Cys), S-C4 bond, oxyanion H-bonds."""
    m = {}
    sg = find(atoms, "A", "CYS", 20, "SG")
    c4 = next((a for a in atoms if a["resi"] == 330 and a["name"] == "C4"), None)
    if sg and c4:
        m["s_c4_dist"] = float(np.linalg.norm(sg["xyz"] - c4["xyz"]))
    ca = find(atoms, "A", "CYS", 20, "CA"); n = find(atoms, "A", "CYS", 20, "N")
    cb = find(atoms, "A", "CYS", 20, "CB")
    if sg and ca and n and cb:
        m["alpha_cat_deg"] = float(angle(n["xyz"], ca["xyz"], cb["xyz"]))
    # oxyanion H-bond donors: backbone N of Cys25-equiv and Gln19-equiv (mapping A24->A19? use generated numbering)
    for donor_chain, donor_resn, donor_resi, donor_name, acc in [
        ("A", "CYS", 20, "N", "O5"), ("A", "GLN", 92, "NE2", "O5"),
    ]:
        d = find(atoms, donor_chain, donor_resn, donor_resi, donor_name)
        a = next((x for x in atoms if x["resi"] == 330 and x["name"] == acc), None)
        if d and a:
            m[f"{donor_name}_{donor_resn}{donor_resi}_O5"] = float(np.linalg.norm(d["xyz"] - a["xyz"]))
    return m

def split_multimodel(path):
    """Yield (label, atom_dicts) per MODEL block in a multimodel PDB."""
    text = Path(path).read_text()
    blocks = re.split(r"MODEL\s+\d+", text)[1:]
    heads = re.findall(r"MODEL\s+(\d+)", text)
    for h, blk in zip(heads, blocks):
        atoms = []
        for l in blk.splitlines():
            if l.startswith(("ATOM", "HETATM")):
                atoms.append({
                    "rec": l[:6].strip(), "name": l[12:16].strip(), "resn": l[17:20].strip(),
                    "chain": l[21], "resi": int(l[22:26]),
                    "xyz": np.array([float(l[30:38]), float(l[38:46]), float(l[46:54])]),
                })
        if atoms:
            yield f"model_{h}", atoms

def evaluate_ensemble(pdb_dir, ref_atoms, label):
    rows = []
    for mp in sorted(Path(pdb_dir).glob("*model*.pdb")) or sorted(pdb_dir.glob("*.pdb")):
        for mlabel, atoms in split_multimodel(mp):
            ca_ref = np.array([a["xyz"] for a in ref_atoms if a["name"] == "CA" and a["resn"] not in ("XTI", "XAC", "HPC")])
            ca_m = np.array([a["xyz"] for a in atoms if a["name"] == "CA" and a["resn"] not in ("XTI", "XAC", "HPC")])
            n = min(len(ca_ref), len(ca_m))
            rec = {"file": mp.name, "model": mlabel}
            if n >= 3:
                rec["ca_rmsd_ref"] = float(kabsch_rmsd(ca_m[:n], ca_ref[:n]))
            rec.update(catalytic_metrics(atoms))
            rows.append(rec)
    return {"label": label, "n_models": len(rows), "per_model": rows}

def summarize(res):
    keys = [k for k in res["per_model"][0] if k not in ("file", "model")]
    out = {}
    for k in keys:
        vals = [r[k] for r in res["per_model"] if k in r and isinstance(r[k], (int, float)) and r[k] is not None]
        if vals:
            out[k] = {"n": len(vals), "mean": float(np.mean(vals)), "std": float(np.std(vals)),
                      "min": float(np.min(vals)), "max": float(np.max(vals))}
    return out

def main():
    ref = read_pdb(PROD / "backbone_0-atomized-bb-True.pdb")
    digest = {"task": "TASK-002", "reference": "production backbone (backbone_0-atomized-bb-True.pdb)"}
    for sub, label in [("substrate_bound_50", "substrate_bound"), ("acyl_50", "acyl_enzyme")]:
        d = ENS / sub
        if not d.exists():
            digest[label] = {"status": "not_found", "path": str(d)}
            continue
        res = evaluate_ensemble(d, ref, label)
        digest[label] = {"status": "completed" if res["n_models"] else "no_models",
                         "n_models": res["n_models"], "summary": summarize(res), "per_model": res["per_model"]}
    out = ENS / "evaluation_digest.json"
    out.write_text(json.dumps(digest, indent=2))
    print("wrote", out)
    for label in ("substrate_bound", "acyl_enzyme"):
        s = digest.get(label, {})
        print(label, s.get("status"), "models:", s.get("n_models"))
        for k, v in (s.get("summary") or {}).items():
            print(f"  {k}: mean={v['mean']:.3f} std={v['std']:.3f} min={v['min']:.3f} max={v['max']:.3f}")

if __name__ == "__main__":
    main()
