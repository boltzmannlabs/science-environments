#!/usr/bin/env python3
"""Matched structural consistency (ESMFold track) for this run.

Comparator = same-predictor native model. Identical preparation for all models.
Fv scRMSD: CA RMSD over VH+VL after Kabsch fit on framework CA (VH non-CDR
positions 1-122 excluding CDRs + all VL 138-244). Per-CDR CA RMSD in that same
framework-defined frame (no per-region realignment). Linker 123-137 excluded.
"""
import json
import numpy as np

RUN = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
CDR = {"HCDR1": list(range(26, 34)), "HCDR2": list(range(51, 59)), "HCDR3": list(range(97, 112))}
FW_H = [i for i in range(1, 123) if not any(i in r for r in CDR.values())]
ESM = RUN + "/results/c5_results/structures/esmfold"


def load_ca(pdb):
    ch = {}
    for line in open(pdb):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            ch.setdefault(line[21], []).append(
                ([float(line[30:38]), float(line[38:46]), float(line[46:54])],
                 float(line[60:66])))
    return {c: (np.array([x[0] for x in v]), np.array([x[1] for x in v])) for c, v in ch.items()}


def esm_fv(pdb):
    ch = load_ca(pdb)
    assert len(ch) == 1, (pdb, list(ch))
    c = list(ch)[0]
    X, P = ch[c]
    assert len(X) == 244, (pdb, len(X))
    return X[:122], P[:122], X[137:244], P[137:244]


def kabsch(P, Q):
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    U, S, Vt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(U @ Vt))
    R = U @ np.diag([1.0, 1.0, d]) @ Vt
    return R, P.mean(0), Q.mean(0)


def rmsd(X, Y):
    return float(np.sqrt(((X - Y) ** 2).sum(1).mean()))


def main():
    pred = json.load(open(RUN + "/analysis/esmfold_predictions.json"))
    models = {r["candidate_id"]: r["path"] for r in pred}
    Hr, Hpr, Lr, Lpr = esm_fv(models["native"])
    out = {}
    for name, pdb in models.items():
        H, Hp, L, Lp = esm_fv(pdb)
        P = np.vstack([H[[i - 1 for i in FW_H]], L])
        Q = np.vstack([Hr[[i - 1 for i in FW_H]], Lr])
        R, Pm, Qm = kabsch(P, Q)
        Ha, La = (H - Pm) @ R + Qm, (L - Pm) @ R + Qm
        rec = {"fv_scrmsd": round(rmsd(np.vstack([Ha, La]), np.vstack([Hr, Lr])), 3),
               "mean_plddt": round(float((Hp.mean() + Lp.mean()) / 2), 2)}
        for k, rng in CDR.items():
            idx = [i - 1 for i in rng]
            rec[k.lower() + "_scrmsd"] = round(rmsd(Ha[idx], Hr[idx]), 3)
        allcdr = [i - 1 for r in CDR.values() for i in r]
        rec["hcdr123_scrmsd"] = round(rmsd(Ha[allcdr], Hr[allcdr]), 3)
        out["esmfold:" + name] = rec
        print("esmfold", name, rec)
    json.dump(out, open(RUN + "/analysis/scrmsd_analysis.json", "w"), indent=2)
    # self-check: native against itself must be 0.000
    assert all(v == 0.0 for k, v in out["esmfold:native"].items() if k.endswith("scrmsd")), out["esmfold:native"]
    print("self-check native=0.000 OK")


if __name__ == "__main__":
    main()
