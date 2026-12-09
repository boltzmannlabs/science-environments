#!/usr/bin/env python3
"""Build the hybrid ternary MD start for Code #1 (BisAb-Model#1 . TNF-a . IL-6Ra).

Rigid bodies (crystal interfaces preserved exactly):
  AdaVL  = 3WD5 L 1-107    -> construct 2-108     (chain L of assembly PDB)
  AdaVH  = 3WD5 H 1-121    -> construct 121-241   (chain H)
  TociVH = 8J6F H 1-119    -> construct 246-364   (chain T 1001-1119; res 1120=ALA/CH1 dropped)
  TociVL = 8J6F L 1-107    -> construct 377-483   (chain S 1001-1107)
  TNF    = 3WD5 A 6-157    -> chain B 1-152
  IL-6Ra = 1N26 A 1-299    -> chain C 1-299       (assembly chain I 2001-2299)

Built segments (templates = Boltz-2 ternary chain A, seq == Code#1 verified):
  Met1   <- Boltz res 1, rigid-aligned onto AdaVL N-frame {N,CA,C} of L res1
  (G4S)3 <- Boltz 109-120, swept along Bezier CA path L107-CA -> H1-CA
  G4S    <- Boltz 242-245, swept H121-CA -> T1-CA
  (G2S)4 <- Boltz 365-376, swept T1119-CA -> S1-CA
  His6   <- Boltz 484-489, rigid-aligned onto TociVL C-frame {N,CA,C} of S1107

Sweep method: each template residue keeps its Boltz-internal geometry (decomposed
in the template's orthonormal frame) and is re-expressed in a parallel-transported
path frame at equal-arc-length CA spacing 3.8 A. Bezier control distance solved so
arc length == (n_link+1)*3.8.

Usage: python build_hybrid_ternary.py <RUNS_DIR> <RES_DIR>
Outputs: <RES_DIR>/complexes/hybrid_ternary_code1.pdb
         <RES_DIR>/analysis/hybrid_build_report.json
"""
import json
import os
import sys

import numpy as np

R = sys.argv[1]
RES = sys.argv[2]
ASSY = f'{RES}/complexes/ternary_assembled_raw.pdb'
BOLTZ = (f'{RES}/raw/boltz2_ternary_code1/boltz_results_ternary_code1/'
         'predictions/ternary_code1/ternary_code1_model_0.pdb')
OUT_PDB = f'{RES}/complexes/hybrid_ternary_code1.pdb'
OUT_JSON = f'{RES}/analysis/hybrid_build_report.json'
SPACING = 3.8

AA3TO1 = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q',
          'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K',
          'MET': 'M', 'PHE': 'F', 'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W',
          'TYR': 'Y', 'VAL': 'V'}


def read_chain(pdb, cid, lo=None, hi=None):
    atoms = {}
    for line in open(pdb):
        if line.startswith(('ATOM', 'HETATM')) and line[21] == cid:
            an = line[12:16].strip()
            el = line[76:78].strip() or (an[0] if an[0] in 'CNOS' else 'C')
            if el == 'H':
                continue
            rn = int(line[22:26])
            if lo is not None and rn < lo:
                continue
            if hi is not None and rn > hi:
                continue
            atoms.setdefault(rn, []).append(
                (rn, line[17:20].strip(), an,
                 np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]), el))
    return atoms


def res_atoms(res):
    return {a[2]: a for a in res}


def ca(rn_res):
    d = res_atoms(rn_res)
    return d['CA'][3] if 'CA' in d else None


def kabsch3(P, Q):
    """Rigid transform mapping P (3 pts) onto Q (3 pts). Returns (R, t, rmsd)."""
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, Wt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ Wt))
    R_row = V @ np.diag([1, 1, d]) @ Wt
    R_col = R_row.T
    t = Q.mean(0) - R_col @ P.mean(0)
    rmsd = float(np.sqrt((((P @ R_col.T + t) - Q) ** 2).sum(1).mean()))
    return R_col, t, rmsd


def xf(rec, Rm, tt):
    return (rec[0], rec[1], rec[2], Rm @ rec[3] + tt, rec[4])


# ---------------- load sources ----------------
asm = {
    'L': read_chain(ASSY, 'L', 1, 107),      # AdaVL
    'H': read_chain(ASSY, 'H', 1, 121),      # AdaVH
    'A': read_chain(ASSY, 'A', 6, 157),      # TNF
    'T': read_chain(ASSY, 'T', 1001, 1120),  # TociVH (+ALA1120 dropped below)
    'S': read_chain(ASSY, 'S', 1001, 1107),  # TociVL
    'I': read_chain(ASSY, 'I', 2001, 2299),  # IL-6R
}
boA = read_chain(BOLTZ, 'A', 1, 489)

panel = json.load(open(f'{R}/panel_sequences.json'))
code1 = panel['constructs']['1']['sequence']
assert len(code1) == 489

# Boltz chain A sequence check
bo_seq = ''.join(AA3TO1[boA[r][0][1]] for r in sorted(boA))
assert bo_seq == code1, 'Boltz chain A != Code#1'

report = {'sources': {'assembly': ASSY, 'boltz': BOLTZ}, 'spacing_A': SPACING}

out_atoms = []   # (chain, resnum, resname, atomname, xyz, el)


def add_chain(atoms_by_res, chain, resmap, drop=()):
    """atoms_by_res: {src_resnum: [recs]}; resmap: src->construct; drop: src resnums."""
    for rn in sorted(atoms_by_res):
        if rn in drop:
            continue
        cr = resmap(rn)
        for a in atoms_by_res[rn]:
            out_atoms.append((chain, cr, a[1], a[2], a[3], a[4]))


# ---------------- rigid fragments ----------------
add_chain(asm['L'], 'A', lambda r: r + 1)                 # AdaVL 2-108
add_chain(asm['H'], 'A', lambda r: r + 120)               # AdaVH 121-241
add_chain(asm['T'], 'A', lambda r: r - 755, drop=(1120,)) # TociVH 246-364
add_chain(asm['S'], 'A', lambda r: r - 624)               # TociVL 377-483
add_chain(asm['A'], 'B', lambda r: r - 5)                 # TNF 1-152
add_chain(asm['I'], 'C', lambda r: r - 2000)              # IL-6R 1-299

# ---------------- rigid terminal transplants ----------------
def rigid_transplant(anchor_boltz, anchor_target, dst_range, dst_chain):
    """Align Boltz anchor res {N,CA,C} onto target {N,CA,C}; copy dst_range from Boltz."""
    Pa = np.array([res_atoms(anchor_boltz)['CA'][3],
                   res_atoms(anchor_boltz)['N'][3],
                   res_atoms(anchor_boltz)['C'][3]])
    Qa = np.array([res_atoms(anchor_target)['CA'][3],
                   res_atoms(anchor_target)['N'][3],
                   res_atoms(anchor_target)['C'][3]])
    Rm, tt, rms = kabsch3(Pa, Qa)
    for rn in dst_range:
        for a in boA[rn]:
            out_atoms.append((dst_chain, rn, a[1], a[2], Rm @ a[3] + tt, a[4]))
    return rms


# Met1: Boltz res2 (AdaVL N-term) frame -> assembly L res1 frame; copy Boltz res1
rms_met = rigid_transplant(boA[2], asm['L'][1], [1], 'A')
# His6: Boltz res483 (TociVL C-term) -> assembly S res1107; copy Boltz 484-489
rms_his = rigid_transplant(boA[483], asm['S'][1107], list(range(484, 490)), 'A')
report['rigid_transplants'] = {'Met1_frame_rmsd_A': round(rms_met, 3),
                               'His6_frame_rmsd_A': round(rms_his, 3)}

# ---------------- swept linkers ----------------
def ca_of(chain_atoms, rn):
    return res_atoms(chain_atoms[rn])['CA'][3]


def bezier(p0, p1, p2, p3, t):
    return ((1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1
            + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3)


def bezier_d(p0, p1, p2, p3, t):
    return (3 * (1 - t) ** 2 * (p1 - p0) + 6 * (1 - t) * t * (p2 - p1)
            + 3 * t ** 2 * (p3 - p2))


def sweep_linker(boltz_lo, boltz_hi, P0, t0, P3, t1, dst_lo, expected_pattern):
    n = boltz_hi - boltz_lo + 1
    target = (n + 1) * SPACING
    # verify Boltz template sequence pattern
    pat = ''.join(AA3TO1[boA[r][0][1]] for r in range(boltz_lo, boltz_hi + 1))
    assert pat == expected_pattern, f'linker pattern {pat} != {expected_pattern}'
    chord = np.linalg.norm(P3 - P0)
    lo_d, hi_d = 0.05 * chord, 4.0 * chord + 10.0

    def arc_len(d):
        p1, p2 = P0 + t0 * d, P3 - t1 * d
        ts = np.linspace(0, 1, 2001)
        pts = np.array([bezier(P0, p1, p2, P3, t) for t in ts])
        return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()), pts, ts, p1, p2

    L_hi, *_ = arc_len(hi_d)
    assert L_hi >= target, f'cannot reach arc length {target} (max {L_hi})'
    for _ in range(80):
        mid = 0.5 * (lo_d + hi_d)
        L, *_ = arc_len(mid)
        if L < target:
            lo_d = mid
        else:
            hi_d = mid
    d = 0.5 * (lo_d + hi_d)
    L, pts_all, ts_all, p1, p2 = arc_len(d)
    # resample at s = i*SPACING, i = 1..n (linker CAs); i=0 and i=n+1 are anchors
    cum = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts_all, axis=0), axis=1))])
    path_pts, path_ts = [], []
    for i in range(1, n + 1):
        s = i * SPACING
        j = int(np.searchsorted(cum, s))
        j = min(max(j, 1), len(cum) - 1)
        frac = (s - cum[j - 1]) / max(1e-9, cum[j] - cum[j - 1])
        t = ts_all[j - 1] + frac * (ts_all[j] - ts_all[j - 1])
        path_pts.append(bezier(P0, p1, p2, P3, t))
        path_ts.append(t)

    # template frame (straight Boltz block)
    CA_f, CA_l = ca_of(boA, boltz_lo), ca_of(boA, boltz_hi)
    xb = (CA_l - CA_f) / np.linalg.norm(CA_l - CA_f)
    v = res_atoms(boA[boltz_lo])['O'][3] - CA_f
    yb = v - (v @ xb) * xb
    yb /= np.linalg.norm(yb)
    zb = np.cross(xb, yb)
    # template offsets per residue (relative to own CA, in template basis)
    offs = {}
    for r in range(boltz_lo, boltz_hi + 1):
        CA_r = ca_of(boA, r)
        offs[r] = {a: (res_atoms(boA[r])[a][3] - CA_r) @ np.stack([xb, yb, zb]).T
                   for a in res_atoms(boA[r])}

    # path frames: tangents + parallel-transported y (fixed-ref projection start)
    tang = []
    for i in range(n):
        t = path_ts[i]
        x = bezier_d(P0, p1, p2, P3, t)
        tang.append(x / np.linalg.norm(x))
    y_ref = yb.copy()
    frames = []
    y_prev = y_ref - (y_ref @ tang[0]) * tang[0]
    y_prev /= np.linalg.norm(y_prev)
    frames.append((tang[0], y_prev, np.cross(tang[0], y_prev)))
    for i in range(1, n):
        dlt = tang[i] - tang[i - 1]
        y = y_prev - (y_prev @ dlt) * dlt / max(1e-12, dlt @ dlt)
        y /= np.linalg.norm(y)
        frames.append((tang[i], y, np.cross(tang[i], y)))
        y_prev = y

    spans = []
    for i, r in enumerate(range(boltz_lo, boltz_hi + 1)):
        x_i, y_i, z_i = frames[i]
        B = np.stack([x_i, y_i, z_i])  # path basis rows
        for a, o in offs[r].items():
            xyz = path_pts[i] + B.T @ o
            cr = dst_lo + i
            out_atoms.append(('A', cr, boA[r][0][1], a, xyz, boA[r][0][4]))
        # span to next CA
        if i + 1 < n:
            spans.append(float(np.linalg.norm(path_pts[i + 1] - path_pts[i])))
    return {'n_res': n, 'chord_A': round(float(chord), 2), 'arc_len_A': round(L, 2),
            'ctrl_dist_A': round(d, 2), 'internal_ca_ca': [round(s, 2) for s in spans]}


# J1: (G4S)3  L107-CA -> H1-CA  -> construct 109-120
j1 = sweep_linker(109, 120, ca_of(asm['L'], 107),
                  (ca_of(asm['L'], 107) - ca_of(asm['L'], 106)) / np.linalg.norm(ca_of(asm['L'], 107) - ca_of(asm['L'], 106)),
                  ca_of(asm['H'], 1),
                  (ca_of(asm['H'], 2) - ca_of(asm['H'], 1)) / np.linalg.norm(ca_of(asm['H'], 2) - ca_of(asm['H'], 1)),
                  109, 'GGGSGGGSGGGS')
# J2: G4S  H121-CA -> T1(1001)-CA -> construct 242-245
j2 = sweep_linker(242, 245, ca_of(asm['H'], 121),
                  (ca_of(asm['H'], 121) - ca_of(asm['H'], 120)) / np.linalg.norm(ca_of(asm['H'], 121) - ca_of(asm['H'], 120)),
                  ca_of(asm['T'], 1001),
                  (ca_of(asm['T'], 1002) - ca_of(asm['T'], 1001)) / np.linalg.norm(ca_of(asm['T'], 1002) - ca_of(asm['T'], 1001)),
                  242, 'GGGS')
# J3: (G2S)4  T1119-CA -> S1(1001)-CA -> construct 365-376
j3 = sweep_linker(365, 376, ca_of(asm['T'], 1119),
                  (ca_of(asm['T'], 1119) - ca_of(asm['T'], 1118)) / np.linalg.norm(ca_of(asm['T'], 1119) - ca_of(asm['T'], 1118)),
                  ca_of(asm['S'], 1001),
                  (ca_of(asm['S'], 1002) - ca_of(asm['S'], 1001)) / np.linalg.norm(ca_of(asm['S'], 1002) - ca_of(asm['S'], 1001)),
                  365, 'GGSGGSGGSGGS')
report['swept_linkers'] = {'(G4S)3_109-120': j1, 'G4S_242-245': j2, '(G2S)4_365-376': j3}

# ---------------- write PDB ----------------
os.makedirs(os.path.dirname(OUT_PDB), exist_ok=True)
n = 0
with open(OUT_PDB, 'w') as f:
    last_chain = None
    for chain, rn, nm, an, xyz, el in out_atoms:
        if last_chain is not None and chain != last_chain:
            f.write('TER\n')
        n += 1
        f.write(f'ATOM  {n%99999:5d} {an:^4s} {nm:>3s} {chain}{rn:4d}    '
                f'{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}{1.0:6.2f}{0.0:6.2f}          {el:>2s}  \n')
        last_chain = chain
    f.write('TER\nEND\n')
report['n_atoms_written'] = n

# ---------------- QA ----------------
# 1. sequence check chain A vs Code#1
seqA = {}
for chain, rn, nm, an, xyz, el in out_atoms:
    if chain == 'A':
        seqA[rn] = nm
got = ''.join(AA3TO1[seqA[r]] for r in sorted(seqA))
qa = {'seqA_eq_code1': got == code1, 'lenA': len(got)}
if got != code1:
    diffs = [(i + 1, code1[i], got[i]) for i in range(min(len(got), 489)) if got[i] != code1[i]]
    qa['first_diffs'] = diffs[:10]
qa['contiguous_A'] = sorted(seqA) == list(range(1, 490))

# 2. peptide bonds C(i)-N(i+1) in chain A
pos = {}
for chain, rn, nm, an, xyz, el in out_atoms:
    pos[(chain, rn, an)] = xyz
bonds, bad = [], []
for i in range(1, 489):
    if ('A', i, 'C') in pos and ('A', i + 1, 'N') in pos:
        d = float(np.linalg.norm(pos[('A', i, 'C')] - pos[('A', i + 1, 'N')]))
        bonds.append(d)
        if not (1.20 <= d <= 1.50):
            bad.append((i, round(d, 2)))
qa['peptide_bonds'] = {'n': len(bonds), 'min': round(min(bonds), 2), 'max': round(max(bonds), 2),
                       'out_of_range': bad[:12]}

# 3. clashes < 2.4 A (|dres|>=2 same chain, or interchain)
from scipy.spatial import cKDTree
heavy = [(chain, rn, an, xyz) for chain, rn, nm, an, xyz, el in out_atoms]
X = np.array([h[3] for h in heavy])
tree = cKDTree(X)
pairs = tree.query_pairs(2.4)
clash = []
for i, j in pairs:
    ci, ri, ani, _ = heavy[i]
    cj, rj,anj, _ = heavy[j]
    if ci == cj and abs(ri - rj) < 2:
        continue
    clash.append((ci, ri, ani, cj, rj, anj, round(float(np.linalg.norm(X[i] - X[j])), 2)))
qa['clashes_lt_2.4A'] = {'n': len(clash), 'worst': sorted(clash, key=lambda c: c[6])[:10]}

# 4. anchor spans
anchors = [('L107->109', ca_of(asm['L'], 107), pos[('A', 109, 'CA')]),
           ('120->H1', pos[('A', 120, 'CA')], ca_of(asm['H'], 1)),
           ('H121->242', ca_of(asm['H'], 121), pos[('A', 242, 'CA')]),
           ('245->T1', pos[('A', 245, 'CA')], ca_of(asm['T'], 1001)),
           ('T1119->365', ca_of(asm['T'], 1119), pos[('A', 365, 'CA')]),
           ('376->S1', pos[('A', 376, 'CA')], ca_of(asm['S'], 1001)),
           ('Met1->VL1', pos[('A', 1, 'CA')], ca_of(asm['L'], 1)),
           ('VL107->His484', ca_of(asm['S'], 1107), pos[('A', 484, 'CA')])]
qa['anchor_ca_ca'] = {k: round(float(np.linalg.norm(a - b)), 2) for k, a, b in anchors}

# 5. disulfide inventory (SG-SG 1.8-2.3 A)
sg = [(chain, rn, xyz) for chain, rn, nm, an, xyz, el in out_atoms if an == 'SG']
ss = []
for i in range(len(sg)):
    for j in range(i + 1, len(sg)):
        d = float(np.linalg.norm(sg[i][2] - sg[j][2]))
        if 1.8 <= d <= 2.3:
            ss.append({'pairs': [(sg[i][0], sg[i][1]), (sg[j][0], sg[j][1])], 'd_A': round(d, 2)})
qa['disulfides'] = ss
his = sorted({(chain, rn) for chain, rn, nm, an, xyz, el in out_atoms if nm == 'HIS'})
qa['his_count'] = len(his)
qa['his_list'] = his
report['qa'] = qa

os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
json.dump(report, open(OUT_JSON, 'w'), indent=1, default=str)
print(json.dumps(report, indent=1, default=str))