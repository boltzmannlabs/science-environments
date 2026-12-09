#!/usr/bin/env python3
"""RUN-20261208-001 Workflow 3: orthogonal cross-validation.

Independent second predictor: Protenix (protenix_base_default_v1.0.0, seed 101,
cycle=10, step=200, sample=1) re-predicted 4 pivotal pairs already modeled with
Boltz-2 (mosaic-local, recycling=3, sampling=100, seed=default):
  Bsn3-1__TNF, Bsn3-1__IL23 (matched control), ND4-V2G2E2G2__TNF,
  ND4-V2G2E2G2__IL23 (top-ranked new design).

Compares: complex confidence (rank_conf/iPAE-derived where available vs Boltz-2
iptm/ptm), heavy-atom inter-chain contacts <4.5 A, and clashes <2.5 A, computed
identically on both models with the same contact routine.

Output: results/.../model_agreement.csv (appended cross-predictor rows).
"""
import csv, json, glob
from pathlib import Path
import numpy as np
import gemmi

RUN = Path(__file__).resolve().parents[1]
ENV = RUN.parents[2]
RESULTS = ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261208-001"

PAIRS = ["Bsn3-1__TNF", "Bsn3-1__IL23", "ND4-V2G2E2G2__TNF", "ND4-V2G2E2G2__IL23"]

def heavy_atoms(cif_path):
    """Return {(chain, resSeq, name): np.array(x,y,z)} for heavy atoms."""
    st = gemmi.read_structure(str(cif_path))
    st.setup_entities()
    st.remove_hydrogens()
    atoms = {}
    for model in st:
        for ch in model:
            for res in ch:
                for at in res:
                    if at.element.name == "H":
                        continue
                    atoms[(ch.name, res.seqid.num, at.name)] = np.array(
                        [at.pos.x, at.pos.y, at.pos.z])
        break  # first model only
    return atoms

def contact_stats(atoms, chains_a, chains_b, cutoff=4.5, clash=2.5):
    ka = [(k, v) for k, v in atoms.items() if k[0] in chains_a]
    kb = [(k, v) for k, v in atoms.items() if k[0] in chains_b]
    A = np.array([v for _, v in ka]) if ka else np.zeros((0, 3))
    B = np.array([v for _, v in kb]) if kb else np.zeros((0, 3))
    if len(A) == 0 or len(B) == 0:
        return 0, None, 0
    n, nc = 0, 0
    dmin = None
    CH = 2000
    for i in range(0, len(A), CH):
        d = np.linalg.norm(A[i:i+CH, None, :] - B[None, :, :], axis=2)
        n += int((d < cutoff).sum())
        nc += int((d < clash).sum())
        m = float(d.min())
        dmin = m if dmin is None else min(dmin, m)
    return n, round(dmin, 2) if dmin is not None else None, nc

def boltz_model(pair):
    fs = glob.glob(str(RUN / "boltz2_predictions" / pair / "results" / "**" / "*_model_0.cif"),
                    recursive=True)
    return fs[0] if fs else None

def protenix_model(pair):
    fs = glob.glob(str(RUN / "protenix_predictions" / pair / "results" / "**" / "*_sample_0.cif"),
                   recursive=True)
    return fs[0] if fs else None

def boltz_conf(pair):
    fs = glob.glob(str(RUN / "boltz2_predictions" / pair / "results" / "**" / "confidence_*_model_0.json"),
                   recursive=True)
    return json.loads(Path(fs[0]).read_text()) if fs else {}

def protenix_conf(pair):
    fs = glob.glob(str(RUN / "protenix_predictions" / pair / "results" / "**" / "*_summary_confidence_sample_0.json"),
                   recursive=True)
    return json.loads(Path(fs[0]).read_text()) if fs else {}

def main():
    rows = []
    for pair in PAIRS:
        bm, pm = boltz_model(pair), protenix_model(pair)
        bc, pc = boltz_conf(pair), protenix_conf(pair)
        entry = {"pair_id": pair,
                 "boltz2_complex_score": bc.get("confidence_score"),
                 "boltz2_iptm": bc.get("iptm"), "boltz2_ptm": bc.get("ptm"),
                 "protenix_rank_confidence": pc.get("rank_confidence"),
                 "protenix_ptm": pc.get("ptm"), "protenix_iptm": pc.get("iptm")}
        # interface chain sets: construct=A; TNF: B; IL23: B(p19)+C(p40)
        chains_b = ("B",) if pair.endswith("TNF") else ("B", "C")
        for tag, model in (("boltz2", bm), ("protenix", pm)):
            if not model:
                entry[f"{tag}_error"] = "model file not found"
                continue
            atoms = heavy_atoms(model)
            n, dmin, nc = contact_stats(atoms, ("A",), chains_b)
            entry[f"{tag}_contacts_lt_4.5A"] = n
            entry[f"{tag}_mindist_A"] = dmin
            entry[f"{tag}_clashes_lt_2.5A"] = nc
        rows.append(entry)

    # write into results as cross-validation table
    out = RESULTS / "cross_validation_protenix.csv"
    keys = []
    for r in rows:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(r)
    print("wrote", out)

if __name__ == "__main__":
    main()