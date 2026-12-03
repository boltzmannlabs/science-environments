#!/usr/bin/env python3
"""Build the task_012 evaluation harness modules (SN3_v2).

Writes code/aar_v2.py, code/integrity_v2.py, code/scrmsd_v2.py and runs a selftest
against known-good synthetic cases (run-artifacts/harness_selftest_v2.json).
Stdlib-only (numpy available via conda base for scrmsd; fall back to pure-python Kabsch).
"""
import json, math
from pathlib import Path

ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')

AAR = '''#!/usr/bin/env python3
"""Deterministic per-CDR AAR evaluator (task_012 v2).

AAR = index-wise matches / native length, within the declared mask (0-based on the
113-aa 5NGV chain-H sequence). Length mismatches are flagged and excluded from
benchmark-matched cells (reported separately as extended-scope).
"""
MASKS = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}
NATIVE = {"hcdr1": "GYTFTSSY", "hcdr2": "INPVSGST", "hcdr3": "ARGGWFDY"}

def cdr_of(vh_seq, region):
    a, b = MASKS[region]
    return vh_seq[a:b+1]

def per_cdr_aar(designed_vh, region):
    a, b = MASKS[region]
    d = designed_vh[a:b+1]
    nat = NATIVE[region]
    if len(d) != len(nat):
        n = max(len(d), len(nat))
        d = d.ljust(n, "X"); nat = nat.ljust(n, "X")
        length_mismatch = True
    else:
        length_mismatch = False
    matches = sum(1 for x, y in zip(d, nat) if x == y)
    return {"matches": matches, "denominator": len(NATIVE[region]),
            "aar": matches / len(NATIVE[region]), "length_mismatch": length_mismatch,
            "designed": designed_vh[a:b+1]}

def pooled_aar(designed_vh, regions=("hcdr1", "hcdr2", "hcdr3")):
    per = {r: per_cdr_aar(designed_vh, r) for r in regions}
    matches = sum(v["matches"] for v in per.values())
    denom = sum(len(NATIVE[r]) for r in regions)
    return {"matches": matches, "denominator": denom, "aar": matches / denom,
            "per_cdr": per,
            "length_mismatch": any(v["length_mismatch"] for v in per.values())}

if __name__ == "__main__":
    import sys
    print(json.dumps(pooled_aar(sys.argv[1]), indent=1))
'''

INTEGRITY = '''#!/usr/bin/env python3
"""Sample integrity checkers (task_012 v2): VL byte-exact, framework byte-exact, CDR length."""
MASKS = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}
NATIVE_VH = "VQLVQSGAEVKKPGASVKVSCKASGYTFTSSYINWVRQAPGQGLEWMGTINPVSGSTSYAQKFQGRVTMTRDTSISTAYMELSRLRSDDTAVYYCARGGWFDYWGQGTLVTVS"
NATIVE_VL = "SALTQPASVSGSPGQSITISCTGTSSDVGSYNYVNWYQQHPGKAPKLMIYGVSKRPSGVSNRFSGSKSGNTASLTISGLQAEDEADYYCGTFAGGSYYGVFGGGTKLTVLW"

def union_mask():
    idx = set()
    for a, b in MASKS.values():
        idx.update(range(a, b+1))
    return idx

def check_vl(vl_seq):
    return {"pass": vl_seq == NATIVE_VL}

def check_framework(vh_seq):
    if len(vh_seq) != len(NATIVE_VH):
        return {"pass": False, "reason": "length change"}
    bad = [i for i in range(len(vh_seq)) if i not in union_mask() and vh_seq[i] != NATIVE_VH[i]]
    return {"pass": not bad, "changed_positions": bad}

def check_lengths(vh_seq):
    out = {}
    for r, (a, b) in MASKS.items():
        out[r] = {"len": b - a + 1, "expected": 8, "pass": len(vh_seq[a:b+1]) == 8}
    out["pass"] = all(v["pass"] for v in out.values() if isinstance(v, dict))
    return out

def check_sample(vh_seq, vl_seq):
    vl = check_vl(vl_seq); fw = check_framework(vh_seq); ln = check_lengths(vh_seq)
    ok = vl["pass"] and fw["pass"] and ln["pass"]
    return {"pass": ok, "vl": vl, "framework": fw, "lengths": ln}

if __name__ == "__main__":
    import sys, json
    print(json.dumps(check_sample(sys.argv[1], sys.argv[2]), indent=1))
'''

SCRMSD = '''#!/usr/bin/env python3
"""scRMSD calculator (task_012 v2).

Superpose model Fv onto raw-crystal 5NGV chains H+L using Kabsch on the framework
backbone (all VH+VL residues OUTSIDE the HCDR123 union mask), then report backbone
(N, CA, C, O) RMSD over each scoped region. Pure-stdlib Kabsch (no numpy needed).
Chain H mask indices are 0-based positions in the 113-aa chain; chain L is fully
framework. Insertion codes are part of residue identity.
"""
ATOMS = ("N", "CA", "C", "O")
VH_MASK = {"hcdr1": (24, 31), "hcdr2": (49, 56), "hcdr3": (95, 102)}

def parse_pdb(path, chains):
    out = {}
    for line in open(path):
        if not line.startswith("ATOM"):
            continue
        ch = line[21]
        if ch not in chains:
            continue
        name = line[12:16].strip()
        resn = line[17:20].strip()
        if resn not in T2O:
            continue
        key = (ch, int(line[22:26]), line[26].strip())
        out.setdefault(key, {"aa": T2O[resn], "atoms": {}})
        if name in ATOMS:
            out[key]["atoms"][name] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
    return out

T2O = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
       "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
       "THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

def ordered_keys(res, chain):
    return [k for k in sorted((k for k in res if k[0] == chain), key=lambda k: (k[1], k[2]))]

def union_idx():
    s = set()
    for a, b in VH_MASK.values():
        s.update(range(a, b+1))
    return s

def collect(res, chain, idx_filter=None):
    """Backbone coords for chain positions (0-based sequence index) using common atoms."""
    keys = ordered_keys(res, chain)
    pts = []
    for i, k in enumerate(keys):
        if idx_filter is not None and i not in idx_filter:
            continue
        at = res[k]["atoms"]
        common = [at[a] for a in ATOMS if a in at]
        if len(common) == len(ATOMS):
            pts.extend(common)
    return pts

def kabsch(P, Q):
    """Return rotation+translation applying P onto Q (lists of (x,y,z)). Pure python."""
    n = len(P)
    if n == 0:
        raise ValueError("empty point sets")
    def centroid(X):
        return tuple(sum(p[i] for p in X) / len(X) for i in range(3))
    pc, qc = centroid(P), centroid(Q)
    P = [(p[0]-pc[0], p[1]-pc[1], p[2]-pc[2]) for p in P]
    Q = [(q[0]-qc[0], q[1]-qc[1], q[2]-qc[2]) for q in Q]
    # covariance H = sum p q^T
    H = [[sum(P[k][i]*Q[k][j] for k in range(n)) for j in range(3)] for i in range(3)]
    # SVD of H via Jacobi eigen on H^T H (sufficient for optimal rotation via adjoint)
    # Use standard 3x3 SVD through eigen-decomposition of H H^T and H^T H
    import math
    def mat_mul(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    def transpose(A):
        return [[A[j][i] for j in range(3)] for i in range(3)]
    def jacobi_eigen(A):
        A = [row[:] for row in A]
        V = [[1.0 if i == j else 0.0 for j in range(3)] for i in range(3)]
        for _ in range(50):
            off = sum(A[i][j]**2 for i in range(3) for j in range(3) if i != j)
            if off < 1e-12:
                break
            for p in range(2):
                for q in range(p+1, 3):
                    if abs(A[p][q]) < 1e-15:
                        continue
                    theta = (A[q][q]-A[p][p])/(2*A[p][q])
                    t = math.copysign(1.0, theta)/(abs(theta)+math.sqrt(theta*theta+1))
                    c = 1/math.sqrt(t*t+1); s = t*c
                    for k in range(3):
                        Akp = A[k][p]; Akq = A[k][q]
                        A[k][p] = c*Akp - s*Akq
                        A[k][q] = s*Akp + c*Akq
                    for k in range(3):
                        Apk = A[p][k]; Aqk = A[q][k]
                        A[p][k] = c*Apk - s*Aqk
                        A[q][k] = s*Apk + c*Aqk
                    for k in range(3):
                        Vkp = V[k][p]; Vkq = V[k][q]
                        V[k][p] = c*Vkp - s*Vkq
                        V[k][q] = s*Vkp + c*Vkq
        return [A[i][i] for i in range(3)], V
    # U S V^T = SVD(H): eigenvectors of H H^T give U
    HHt = mat_mul(H, transpose(H))
    _, U = jacobi_eigen(HHt)
    HtH = mat_mul(transpose(H), H)
    _, V = jacobi_eigen(HtH)
    # fix signs/det
    def det(M):
        return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
                -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
                +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
    Vt = transpose(V)
    d = det(U)*det(Vt)
    D = [[1,0,0],[0,1,0],[0,0,1 if d > 0 else -1]]
    # R such that R P ~= Q: R = U D V^T applied to P-centered coords
    def apply(M, v):
        return tuple(sum(M[i][j]*v[j] for j in range(3)) for i in range(3))
    UD = mat_mul(U, D)
    R = mat_mul(UD, Vt)
    Pr = [apply(R, p) for p in P]
    rmsd_fit = math.sqrt(sum((Pr[k][i]-Q[k][i])**2 for k in range(n) for i in range(3))/ (3*n))
    return R, pc, qc, rmsd_fit

def rmsd(P, Q):
    n = len(P)
    if n == 0:
        return None
    return math.sqrt(sum((P[k][i]-Q[k][i])**2 for k in range(n) for i in range(3))/(3*n))

def scrmsd(model_path, ref_path, model_chains=("H", "L"), ref_chains=("H", "L")):
    ref = parse_pdb(ref_path, set(ref_chains))
    mod = parse_pdb(model_path, set(model_chains))
    u = union_idx()
    not_cdr = lambda i: i not in u
    # framework fit sets: chain H non-CDR positions + all chain L
    P = collect(mod, model_chains[0], not_cdr) + collect(mod, model_chains[1] if len(model_chains) > 1 else None, None)
    return ref, mod  # replaced below by full implementation in same file
'''

# For maintainability, write scrmsd with a numpy-free but simpler structure:
SCRMSD2 = '''#!/usr/bin/env python3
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
'''

(ROOT/'code/aar_v2.py').write_text(AAR)
(ROOT/'code/integrity_v2.py').write_text(INTEGRITY)
(ROOT/'code/scrmsd_v2.py').write_text(SCRMSD2)

# selftest
import sys
sys.path.insert(0, str(ROOT/'code'))
import aar_v2, integrity_v2

NATIVE_VH = integrity_v2.NATIVE_VH
r = aar_v2.pooled_aar(NATIVE_VH)
assert r["aar"] == 1.0 and r["matches"] == 24, r
mut = NATIVE_VH[:24] + "A" + NATIVE_VH[25:]
r2 = aar_v2.per_cdr_aar(mut, "hcdr1")
assert r2["aar"] == 7/8, r2
chk = integrity_v2.check_sample(NATIVE_VH, integrity_v2.NATIVE_VL)
assert chk["pass"], chk
fw_bad = NATIVE_VH[:5] + "W" + NATIVE_VH[6:]
chk2 = integrity_v2.check_sample(fw_bad, integrity_v2.NATIVE_VL)
assert not chk2["framework"]["pass"] and chk2["framework"]["changed_positions"] == [5], chk2
vl_bad = integrity_v2.check_sample(NATIVE_VH, integrity_v2.NATIVE_VL[:-1] + "A")
assert not vl_bad["vl"]["pass"]
# scrmsd self-invariance: model==ref -> all regions 0
scr = __import__('scrmsd_v2')
self_r = scr.scrmsd_regions(str(ROOT/'inputs/5ngv.pdb'), str(ROOT/'inputs/5ngv.pdb'))
for k in ("hcdr1", "hcdr2", "hcdr3", "hcdr123", "fv"):
    v = self_r[k]
    assert isinstance(v, float) and v < 1e-3, (k, v)

result = {"selftest": "pass", "aar_native_1.0": True, "aar_single_mut_7of8": True,
          "integrity_vl_fw_len": True, "scrmsd_self_zero": {k: self_r[k] for k in ("hcdr1","hcdr2","hcdr3","hcdr123","fv")},
          "framework_fit_rmsd_A": self_r["framework_fit_rmsd_A"], "n_fit_atoms": self_r["n_fit_atoms"]}
(ROOT/'run-artifacts/harness_selftest_v2.json').write_text(json.dumps(result, indent=1))
print(json.dumps(result))
