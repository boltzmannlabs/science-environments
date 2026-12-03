#!/usr/bin/env python3
"""scRMSD calculator (task_012 v2). Backbone N/CA/C/O; Kabsch framework fit.

Usage:
  scrmsd_v2.py MODEL.pdb REF.pdb MODEL_H MODEL_L REF_H REF_L [--json OUT.json]
Framework = all chain-H positions outside the HCDR123 union + all chain-L positions.
Regions reported: hcdr1, hcdr2, hcdr3, hcdr123, fv, framework.
Uses conda-base numpy when available; pure-python fallback otherwise.
"""
import json, math, sys
from pathlib import Path

ATOMS = ("N", "CA", "C", "O")
T2O = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
       "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
       "THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
VH_MASK = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}

def parse_pdb(path):
    res = {}
    for line in open(path):
        if not line.startswith("ATOM"):
            continue
        resn = line[17:20].strip()
        if resn not in T2O:
            continue
        name = line[12:16].strip()
        if name not in ATOMS:
            continue
        ch = line[21]
        key = (ch, int(line[22:26]), line[26].strip() or " ")
        res.setdefault(key, {"aa": T2O[resn], "atoms": {}})
        res[key]["atoms"][name] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
    return res

def chain_keys(res, chain):
    return sorted((k for k in res if k[0] == chain), key=lambda k: (k[1], k[2]))

def union_idx():
    s = set()
    for a, b in VH_MASK.values():
        s.update(range(a, b+1))
    return s

def coords_for(res, chain, pred=None):
    keys = chain_keys(res, chain)
    out = []
    for i, k in enumerate(keys):
        if pred is not None and not pred(i):
            continue
        at = res[k]["atoms"]
        if all(a in at for a in ATOMS):
            out.extend(at[a] for a in ATOMS)
    return out

def kabsch_rmsd_transform(P, Q):
    try:
        import numpy as np
        P = np.array(P); Q = np.array(Q)
        pc, qc = P.mean(0), Q.mean(0)
        P0, Q0 = P - pc, Q - qc
        V, S, Wt = np.linalg.svd(P0.T @ Q0)
        d = np.sign(np.linalg.det(V @ Wt))
        D = np.diag([1, 1, d])
        R = V @ D @ Wt
        Pr = P0 @ R
        rmsd_fit = float(np.sqrt(((Pr - Q0) ** 2).sum() / len(P)))
        return lambda X: (np.array(X) - pc) @ R + qc, rmsd_fit
    except ImportError:
        return _kabsch_pure(P, Q)

def _kabsch_pure(P, Q):
    n = len(P)
    def cen(X):
        return tuple(sum(p[i] for p in X)/len(X) for i in range(3))
    pc, qc = cen(P), cen(Q)
    P0 = [(p[0]-pc[0], p[1]-pc[1], p[2]-pc[2]) for p in P]
    Q0 = [(q[0]-qc[0], q[1]-qc[1], q[2]-qc[2]) for q in Q]
    H = [[sum(P0[k][i]*Q0[k][j] for k in range(n)) for j in range(3)] for i in range(3)]
    import itertools
    def matmul(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    def trans(A):
        return [[A[j][i] for j in range(3)] for i in range(3)]
    def jacobi(A):
        A = [r[:] for r in A]
        V = [[1.0 if i == j else 0.0 for j in range(3)] for i in range(3)]
        for _ in range(60):
            off = sum(A[i][j]**2 for i in range(3) for j in range(3) if i != j)
            if off < 1e-14:
                break
            for p in range(2):
                for q in range(p+1, 3):
                    if abs(A[p][q]) < 1e-16:
                        continue
                    th = (A[q][q]-A[p][p])/(2*A[p][q])
                    t = math.copysign(1.0, th)/(abs(th)+math.sqrt(th*th+1))
                    c = 1/math.sqrt(t*t+1); s = t*c
                    G = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
                    G[p][p] = c; G[q][q] = c; G[p][q] = s; G[q][p] = -s
                    A = matmul(matmul(trans(G), A), G)
                    V = matmul(V, G)
        return [A[i][i] for i in range(3)], V
    ev, U = jacobi(matmul(H, trans(H)))
    _, V = jacobi(matmul(trans(H), H))
    def det(M):
        return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
                -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
    Vt = trans(V)
    d = det(U)*det(Vt)
    D = [[1, 0, 0], [0, 1, 0], [0, 0, 1 if d > 0 else -1]]
    R = matmul(matmul(U, D), Vt)
    def transform(X):
        out = []
        for x in X:
            v = (x[0]-pc[0], x[1]-pc[1], x[2]-pc[2])
            out.append(tuple(sum(R[i][j]*v[j] for j in range(3)) + qc[i] for i in range(3)))
        return out
    Pr = transform(P)
    rmsd_fit = math.sqrt(sum((Pr[k][i]-Q[k][i])**2 for k in range(n) for i in range(3))/(3*n))
    return transform, rmsd_fit

def rmsd(P, Q):
    try:
        import numpy as _np
        P = _np.asarray(P, dtype=float); Q = _np.asarray(Q, dtype=float)
        if P.size == 0:
            return None
        return float(_np.sqrt(((P - Q) ** 2).sum() / P.size))
    except ImportError:
        pass
    if not P:
        return None
    return math.sqrt(sum((P[k][i]-Q[k][i])**2 for k in range(len(P)) for i in range(3))/(3*len(P)))

def scrmsd_regions(model_path, ref_path, mh="H", ml="L", rh="H", rl="L"):
    ref = parse_pdb(ref_path)
    mod = parse_pdb(model_path)
    u = union_idx()
    fit_P = coords_for(mod, mh, lambda i: i not in u) + coords_for(mod, ml)
    fit_Q = coords_for(ref, rh, lambda i: i not in u) + coords_for(ref, rl)
    if len(fit_P) != len(fit_Q):
        return {"error": f"framework atom count mismatch model {len(fit_P)} vs ref {len(fit_Q)}"}
    transform, fit_rmsd = kabsch_rmsd_transform(fit_P, fit_Q)
    def region_idx(regions):
        s = set()
        for r in regions:
            a, b = VH_MASK[r]
            s.update(range(a, b+1))
        return s
    out = {"framework_fit_rmsd_A": fit_rmsd, "n_fit_atoms": len(fit_P)}
    for name, regions in (("hcdr1", ("hcdr1",)), ("hcdr2", ("hcdr2",)), ("hcdr3", ("hcdr3",)),
                          ("hcdr123", ("hcdr1", "hcdr2", "hcdr3"))):
        idx = region_idx(regions)
        Pm = coords_for(mod, mh, lambda i, s=idx: i in s)
        Qr = coords_for(ref, rh, lambda i, s=idx: i in s)
        if len(Pm) != len(Qr):
            out[name] = {"error": f"atom count mismatch {len(Pm)} vs {len(Qr)}"}
            continue
        out[name] = rmsd(transform(Pm), Qr)
    Pfv = coords_for(mod, mh) + coords_for(mod, ml)
    Qfv = coords_for(ref, rh) + coords_for(ref, rl)
    out["fv"] = rmsd(transform(Pfv), Qfv) if len(Pfv) == len(Qfv) else {"error": "fv atom count mismatch"}
    return out

if __name__ == "__main__":
    args = sys.argv[1:]
    model, ref = args[0], args[1]
    kw = {}
    if len(args) > 2: kw["mh"] = args[2]
    if len(args) > 3: kw["ml"] = args[3]
    if len(args) > 4: kw["rh"] = args[4]
    if len(args) > 5: kw["rl"] = args[5]
    res = scrmsd_regions(model, ref, **kw)
    print(json.dumps(res, indent=1))
