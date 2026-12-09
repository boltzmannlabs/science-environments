#!/usr/bin/env python3
"""Ternary rigid-body assembly: BisAb(Code#1) x TNF-alpha(3WD5) x IL-6R(1N26).

Preserves crystallographic binding modes:
  - Ada arm (3WD5 H 1-122 VH, L 1-107 VL) bound to TNF (3WD5 A 6-157), as in crystal.
  - Toci arm (8J6F H 1-120 VH, L 1-107 VL) transferred onto FULL IL-6R (1N26 A 1-299)
    by rigid superposition of the 8J6F chain-I fragment (P08887 215-309) onto the
    corresponding 1N26 region (residues p-19; verified 66/66 identity, CA RMSD 0.89 A).
Searches the relative placement of the two bodies so that:
  - the inter-arm G4S linker can span AdaVH-C122 <-> TociVH-N1 (CA-CA 7-14 A),
  - no hard steric clashes (<2.9 A heavy atoms),
  - neither antigen is occluded by the other body.
Outputs: best pose PDB (no linkers yet) + junction geometry report JSON.
"""
import json, math, sys
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize

R = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = sys.argv[2] if len(sys.argv) > 2 else '.'

T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
       'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
       'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def load_heavy(pdb, chain, lo=None, hi=None):
    """Return list of (resnum, resname, atomname, xyz) for heavy atoms."""
    atoms = []
    for line in open(pdb):
        if not line.startswith('ATOM'):
            continue
        if line[21] != chain:
            continue
        rn = int(line[22:26])
        if lo is not None and rn < lo: continue
        if hi is not None and rn > hi: continue
        el = line[76:78].strip()
        if el == 'H': continue
        if not el:
            el = (an0 := line[12:16].strip())[0]
            el = el if el in ('C', 'N', 'O', 'S') else 'C'
        atoms.append((rn, line[17:20].strip(), line[12:16].strip(),
                      np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]), el))
    return atoms

def ca_map(atoms):
    d = {}
    for rec in atoms:
        rn, nm, an, xyz = rec[0], rec[1], rec[2], rec[3]
        if an == 'CA':
            d[rn] = (nm, xyz)
    return d

def kabsch(P, Q):
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, Wt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ Wt))
    R_row = V @ np.diag([1, 1, d]) @ Wt   # q ~ p_c @ R_row (row convention)
    R_col = R_row.T                        # column convention: q ~ R_col @ p_c
    return R_col, Q.mean(0) - R_col @ P.mean(0)

def rot_from_axis_angle(w):
    th = np.linalg.norm(w)
    if th < 1e-12:
        return np.eye(3)
    k = w / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(th) * K + (1 - math.cos(th)) * (K @ K)

def rand_rot(rng):
    # uniform SO(3) via quaternion
    u1, u2, u3 = rng.random(3)
    q = np.array([math.sqrt(1-u1)*math.sin(2*math.pi*u2), math.sqrt(1-u1)*math.cos(2*math.pi*u2),
                  math.sqrt(u1)*math.sin(2*math.pi*u3), math.sqrt(u1)*math.cos(2*math.pi*u3)])
    w, x, y, z = q
    return np.array([
        [1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)],
        [2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)],
        [2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)]])

def unit_sphere(n, rng):
    v = rng.standard_normal((n, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v

# ---------------- load bodies ----------------
ada_vh = load_heavy(f'{R}/inputs/3wd5.pdb', 'H', 1, 121)
ada_vl = load_heavy(f'{R}/inputs/3wd5.pdb', 'L', 1, 107)
tnf    = load_heavy(f'{R}/inputs/3wd5.pdb', 'A', 6, 157)
toc_vh = load_heavy(f'{R}/inputs/8j6f.pdb', 'H', 1, 120)
toc_vl = load_heavy(f'{R}/inputs/8j6f.pdb', 'L', 1, 107)
frag   = load_heavy(f'{R}/inputs/8j6f.pdb', 'I')
il6r   = load_heavy(f'{R}/inputs/1n26.pdb', 'A', 1, 299)

# fragment -> 1N26 superposition (p <-> p-19)
cf, c1 = ca_map(frag), ca_map(il6r)
pairs = [(cf[p][1], c1[p-19][1]) for p in sorted(cf) if (p-19) in c1 and cf[p][0] == c1[p-19][0]]
P = np.array([a for a, b in pairs]); Q = np.array([b for a, b in pairs])
Rm, tt = kabsch(P, Q)
rms = np.sqrt((((P @ Rm.T + tt) - Q)**2).sum(1).mean())
print(f'fragment->1N26 superposition: {len(pairs)} pairs, RMSD {rms:.2f} A')
assert rms < 1.5, 'fragment/1N26 mismatch too large'

def xf(atoms, Rm=None, tt=None):
    if Rm is None:
        return [(rec[0], rec[1], rec[2], rec[3].copy(), rec[4]) for rec in atoms]
    return [(rec[0], rec[1], rec[2], Rm @ rec[3] + tt, rec[4]) for rec in atoms]

toc_vh_t = xf(toc_vh, Rm, tt)
toc_vl_t = xf(toc_vl, Rm, tt)

# Body A = Ada VH+VL+TNF ; Body B = Toci VH+VL (transferred) + IL-6R (1N26 coords)
bodyA = ada_vh + ada_vl + tnf
bodyB = toc_vh_t + toc_vl_t + xf(il6r)

# anchors (CA)
caA = ca_map(ada_vh)   # AdaVH
caB = ca_map(toc_vh_t) # TociVH transferred
C122 = caA[121][1]     # AdaVH C-term anchor (VH ends at 121, ...LVTVSS)
N1B  = caB[1][1]       # TociVH N-term anchor
print('AdaVH res121:', caA[121][0], ' TociVH res1:', caB[1][0])

A_xyz = np.array([a[3] for a in bodyA])
B_xyz = np.array([b[3] for b in bodyB])
treeB = cKDTree(B_xyz)
# antigen-occlusion proxy sets: TNF atoms (body A idx) and IL6R atoms (body B idx)
nA_ada = len(ada_vh) + len(ada_vl)
tnf_idx = np.arange(nA_ada, len(bodyA))
nB_toci = len(toc_vh_t) + len(toc_vl_t)
il6r_idx = np.arange(nB_toci, len(bodyB))
treeA_ada = None  # built per pose below

def pose_score_dummy():
    pass

# ---------------- grid search ----------------
def axis_angle(Rm_):
    th = math.acos(max(-1.0, min(1.0, (np.trace(Rm_) - 1) / 2)))
    if th < 1e-6:
        return np.zeros(3)
    ax = np.array([Rm_[2,1]-Rm_[1,2], Rm_[0,2]-Rm_[2,0], Rm_[1,0]-Rm_[0,1]])
    return ax / (2 * np.sin(th)) * th

# fixed trees for occlusion checks (body B coords are static)
tree_toci_arm = cKDTree(B_xyz[:nB_toci])          # Toci VH+VL (in B)
tree_il6r     = cKDTree(B_xyz[il6r_idx])          # IL-6R (in B)
tnf_xyz       = A_xyz[nA_ada:]                    # TNF atoms (in A)

def eval_pose(Ap):
    d, _ = treeB.query(Ap, k=1, distance_upper_bound=3.6)
    fin = np.isfinite(d)
    hard = int(np.sum(fin & (d < 2.9)))
    soft = int(np.sum(fin & (d >= 2.9) & (d < 3.6)))
    # TNF (A) vs Toci arm (B): hard zone <5 A
    d1, _ = tree_toci_arm.query(Ap[nA_ada:], k=1, distance_upper_bound=5.0)
    occ1 = int(np.sum(np.isfinite(d1)))
    # IL6R (B) vs Ada arm (A): hard zone <5 A
    d2, _ = tree_il6r.query(Ap[:nA_ada], k=1, distance_upper_bound=5.0)
    occ2 = int(np.sum(np.isfinite(d2)))
    return hard, soft, occ1, occ2

rng = np.random.default_rng(20261208)
N_ROT = 3000
N_DIR = 6
results = []
SPAN0 = 11.0
for i in range(N_ROT):
    Rm_ap = rand_rot(rng)
    C122r = Rm_ap @ C122
    for u in unit_sphere(N_DIR, rng):
        t = N1B + SPAN0 * u - C122r
        Ap = A_xyz @ Rm_ap.T + t
        hard, soft, occ1, occ2 = eval_pose(Ap)
        if hard > 40:
            continue
        score = hard * 10 + soft + 3 * occ1 + 3 * occ2
        results.append((score, hard, soft, occ1, occ2, i, Rm_ap.copy(), t.copy()))

results.sort(key=lambda r: r[0])
print(f'poses evaluated: {len(results)}; top scores: {[round(r[0],1) for r in results[:8]]}')
assert results, 'no feasible pose found'

# ---------------- refine top candidates ----------------
best = None
refined = []
for score, hard, soft, o1, o2, i, R0, t0 in results[:20]:
    def obj(p):
        w = p[:3]; t = p[3:]
        Rm_ = rot_from_axis_angle(w)
        Ap = A_xyz @ Rm_.T + t
        C = Rm_ @ C122 + t
        span = float(np.linalg.norm(C - N1B))
        h, s, c1, c2 = eval_pose(Ap)
        span_pen = 8.0 * max(0.0, abs(span - SPAN0) - 2.0) ** 2
        return 10 * h + s + 3 * c1 + 3 * c2 + span_pen
    w0 = axis_angle(R0)
    res = minimize(obj, np.concatenate([w0, t0]), method='Nelder-Mead',
                   options={'maxiter': 800, 'xatol': 0.02, 'fatol': 0.2})
    refined.append((float(res.fun), i))
    if best is None or res.fun < best[0]:
        best = (float(res.fun), res.x, i)
print('best refined objective:', round(best[0], 2), 'grid idx', best[2])
assert best is not None and best[1] is not None, 'refinement failed'

# ---------------- write best pose PDB ----------------
w = best[1][:3]; t = best[1][3:]
Rm_f = rot_from_axis_angle(w)
Ap = A_xyz @ Rm_f.T + t
C122f = Rm_f @ C122 + t
span = float(np.linalg.norm(C122f - N1B))
# clash counts at final pose
d, _ = treeB.query(Ap, k=1, distance_upper_bound=3.6)
hard = int(np.sum(np.isfinite(d) & (d < 2.9))); soft = int(np.sum(np.isfinite(d) & (d >= 2.9) & (d < 3.6)))

chain_map = {}
def write_pdb(path):
    with open(path, 'w') as f:
        n = 0
        def emit(atoms, chain, Rm=None, tt=None, resoffset=0):
            nonlocal n
            for rec in atoms:
                rn, nm, an, xyz, el = rec
                p = xyz if Rm is None else Rm @ xyz + tt
                n += 1
                f.write(f'ATOM  {n%99999:5d} {an:^4s} {nm:>3s} {chain}{rn+resoffset:4d}    '
                        f'{p[0]:8.3f}{p[1]:8.3f}{p[2]:8.3f}{1.0:6.2f}{0.0:6.2f}          {el:>2s}  \n')
        emit([(r[0], r[1], r[2], r[3], r[4]) for r in ada_vh], 'H', Rm_f, t)
        emit([(r[0], r[1], r[2], r[3], r[4]) for r in ada_vl], 'L', Rm_f, t)
        emit([(r[0], r[1], r[2], r[3], r[4]) for r in tnf], 'A', Rm_f, t)
        emit(toc_vh_t, 'T', None, None, resoffset=1000)
        emit(toc_vl_t, 'S', None, None, resoffset=1000)
        emit(il6r, 'I', None, None, resoffset=2000)
        f.write('END\n')

write_pdb(f'{OUT}/ternary_assembled_raw.pdb')
report = {
    'fragment_1n26_superposition_rmsd_A': round(float(rms), 3),
    'junction': {
        'ada_anchor': '3WD5 H res122 (VH C-term)',
        'toci_anchor': '8J6F H res1 (VH N-term)',
        'ca_ca_span_A': round(span, 2),
        'g4s_max_span_A': 14.0,
        'feasible': bool(7.0 <= span <= 14.0),
    },
    'clashes_at_best_pose': {'hard_lt_2.9A': hard, 'soft_2.9_3.6A': soft},
    'chains': {'H': 'AdaVH (3WD5, transformed)', 'L': 'AdaVL (3WD5, transformed)',
               'A': 'TNF-a (3WD5, transformed)', 'T': 'TociVH (8J6F, IL6R-transferred frame, +1000)',
               'S': 'TociVL (8J6F, +1000)', 'I': 'IL-6R (1N26, +2000)'},
    'n_poses_evaluated': len(results),
    'note': 'linkers NOT yet modeled; rigid bodies only',
}
json.dump(report, open(f'{OUT}/ternary_assembly_report.json', 'w'), indent=1)
print(json.dumps(report, indent=1))