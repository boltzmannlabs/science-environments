#!/usr/bin/env python3
"""EP3b: RMSD complex @H3-align (paper Sec 5.2 variant) — fresh implementation, labeled.

Definition (frozen in run_005 evaluation contract BEFORE generation):
  Kabsch fit on the CDR-H3 region CA atoms (19 residues, chain C IMGT 105-117
  incl. insertion codes), then RMSD over the entire antigen-antibody complex
  CA atoms (chains C + B + A) applying that rigid transform. No other fitting.

Inputs: two PDBs in the same complex frame (candidate, native reference),
chain IDs C/B/A, IMGT numbering with insertion codes for chain C.
Output JSON: {"rmsd_complex_h3align_A": float, "n_h3_fit_atoms": int,
              "n_complex_atoms": int, "kabsch_rmsd_h3_A": float}

This is a labeled reimplementation of the paper's Sec 5.2 description, which
conflicts with Appendix C; it is NOT the released-evaluator EP3a/EP3c forms.
"""
import json
import sys

import numpy as np

H3_TOKENS = ["105", "106", "107", "108", "109", "110", "111", "111A", "111B",
             "111C", "112C", "112B", "112A", "112", "113", "114", "115",
             "116", "117"]


def read_ca(path):
    ca = {"C": [], "B": [], "A": []}
    for line in open(path):
        if not line.startswith("ATOM"):
            continue
        ch = line[21]
        if ch not in ca or line[12:16].strip() != "CA":
            continue
        num = line[23:27].strip()
        ic = line[27].strip() if len(line) > 27 else ""
        ca[ch].append((num + ic, float(line[30:38]), float(line[38:46]),
                       float(line[46:54])))
    return ca


def kabsch_rmsd(P, Q):
    """RMSD after optimal Kabsch rotation+translation of P onto Q."""
    P = np.asarray(P)
    Q = np.asarray(Q)
    assert P.shape == Q.shape
    Pc = P - P.mean(axis=0)
    Qc = Q - Q.mean(axis=0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1.0, 1.0, d])
    R = Vt.T @ D @ U.T
    Prot = (R @ Pc.T).T
    rmsd_fit = np.sqrt(((Prot - Qc) ** 2).sum(axis=1).mean())
    t = Q.mean(axis=0) - P.mean(axis=0) @ R.T
    return rmsd_fit, R, t


def main(cand_path, native_path, out_path):
    cand = read_ca(cand_path)
    nat = read_ca(native_path)
    # fit set: candidate H3 CA matched to native H3 CA by IMGT token
    h3_c = {t[0]: t[1:] for t in cand["C"] if t[0] in H3_TOKENS}
    h3_n = {t[0]: t[1:] for t in nat["C"] if t[0] in H3_TOKENS}
    common = sorted(set(h3_c) & set(h3_n))
    if len(common) < 3:
        raise SystemExit("EP3b: fewer than 3 common H3 CA atoms; UNAVAILABLE")
    P = np.array([h3_c[t] for t in common])
    Q = np.array([h3_n[t] for t in common])
    rmsd_fit, R, t = kabsch_rmsd(P, Q)
    # complex RMSD under that rigid transform: chains C, B, A all CA
    total = 0.0
    n = 0
    for ch in ("C", "B", "A"):
        cc = np.array([x[1:] for x in cand[ch]])
        nn = np.array([x[1:] for x in nat[ch]])
        if len(cc) == 0 or len(cc) != len(nn):
            raise SystemExit(
                f"EP3b: chain {ch} CA count mismatch "
                f"({len(cc)} vs {len(nn)}); UNAVAILABLE")
        cc_t = (R @ cc.T).T + t
        total += ((cc_t - nn) ** 2).sum(axis=1).sum()
        n += len(cc)
    rmsd_complex = np.sqrt(total / n)
    out = {
        "metric": "RMSD_complex_H3align",
        "label": "EP3b RMSD complex @H3-align (paper Sec 5.2 variant, fresh "
                 "implementation; not comparable to Table-1 aggregate without "
                 "naming this variant)",
        "rmsd_complex_h3align_A": float(rmsd_complex),
        "kabsch_rmsd_h3_A": float(rmsd_fit),
        "n_h3_fit_atoms": len(common),
        "n_complex_atoms": n,
        "cand": cand_path,
        "native": native_path,
    }
    json.dump(out, open(out_path, "w"), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])
