#!/usr/bin/env python3
"""Validate the Boltz-2 ternary prediction (Code #1 BisAb + TNF-a + IL-6Ra).

Checks:
  1. Chain sequences vs prediction_sequences.json (Code #1, 3WD5-A, 1N26-A).
  2. Domain internal fidelity vs crystal templates (CA RMSD after Kabsch):
       AdaVH/AdaVL vs 3WD5 H/L; TociVH/TociVL vs 8J6F H/L;
       TNF vs 3WD5 A; IL-6R vs 1N26 A.
  3. Relative (interface) geometry: superpose Boltz arm onto crystal arm, then
     measure where the Boltz antigen lands vs the crystal antigen placement.
  4. Interface contact-pattern Jaccard (Boltz vs crystal).
  5. Clash scan (heavy atoms < 2.6 A, interchain + far-sequence intrachain).
  6. Confidence: pLDDT per chain and per construct region.

Usage: python validate_boltz_ternary.py <RUNS_DIR> <RES_DIR>
Writes: <RES_DIR>/analysis/boltz_ternary_validation.json
"""
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

R = sys.argv[1] if len(sys.argv) > 1 else '.'
RES = sys.argv[2] if len(sys.argv) > 2 else '.'
OUT = os.path.join(RES, 'analysis')
os.makedirs(OUT, exist_ok=True)
PRED_DIR = os.path.join(RES, 'raw/boltz2_ternary_code1/boltz_results_ternary_code1/predictions/ternary_code1')
BOLTZ_PDB = os.path.join(PRED_DIR, 'ternary_code1_model_0.pdb')

AA3to1 = {
    'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q',
    'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K',
    'MET': 'M', 'PHE': 'F', 'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W',
    'TYR': 'Y', 'VAL': 'V', 'MSE': 'M',
}


def read_chain(pdb, cid):
    """Heavy atoms of one chain: list of (resnum, resname, atomname, xyz, element)."""
    atoms = []
    with open(pdb) as fh:
        for line in fh:
            if line.startswith(('ATOM', 'HETATM')) and line[21] == cid:
                an = line[12:16].strip()
                el = line[76:78].strip() or (an[0] if an[0] in 'CNOS' else 'C')
                if el == 'H':
                    continue
                atoms.append((int(line[22:26]), line[17:20].strip(), an,
                              np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]), el))
    return atoms


def seq_of(atoms):
    seen = {}
    for rn, rname, an, xyz, el in atoms:
        if an == 'CA':
            seen[rn] = AA3to1.get(rname, 'X')
    return ''.join(seen[k] for k in sorted(seen))


def ca(atoms, lo=None, hi=None):
    """resnum -> CA xyz, optionally restricted to [lo, hi]."""
    d = {}
    for rn, rname, an, xyz, el in atoms:
        if an == 'CA' and (lo is None or lo <= rn <= hi):
            d[rn] = xyz
    return d


def kabsch(P, Q):
    """Verified convention (same as ternary_assembly.py).
    Returns (rmsd, transform_fn) with q ~ R_col @ p + t (column convention)."""
    Pc, Qc = P - P.mean(0), Q - Q.mean(0)
    V, S, Wt = np.linalg.svd(Pc.T @ Qc)
    d = np.sign(np.linalg.det(V @ Wt))
    R_row = V @ np.diag([1, 1, d]) @ Wt   # q ~ p_c @ R_row (row convention)
    R_col = R_row.T                        # column convention: q ~ R_col @ p_c
    t = Q.mean(0) - R_col @ P.mean(0)
    rmsd = float(np.sqrt((((P @ R_col.T + t) - Q) ** 2).sum(1).mean()))
    return rmsd, (lambda X: X @ R_col.T + t)


def bounds_from_parts(parts):
    b, pos = {}, 1
    for p in parts:
        b[p['part']] = (pos, pos + p['len'] - 1)
        pos += p['len']
    return b, pos - 1


report = {}

# ---------- 1. sequences ----------
bA, bB, bC = (read_chain(BOLTZ_PDB, c) for c in 'ABC')
seqA, seqB, seqC = seq_of(bA), seq_of(bB), seq_of(bC)
pred = json.load(open(os.path.join(R, 'inputs/prediction_sequences.json')))
panel = json.load(open(os.path.join(R, 'panel_sequences.json')))
parts = panel['constructs']['1']['parts']
bounds, total = bounds_from_parts(parts)
report['construct_total_len'] = total
report['chain_lengths'] = {'A': len(seqA), 'B': len(seqB), 'C': len(seqC)}
report['seqA_matches_code1'] = (seqA == pred['bisab'])
report['seqB_matches_3wd5A'] = (seqB == pred['tnf'])
report['seqC_matches_1n26A'] = (seqC == pred['il6r'])
report['construct_bounds'] = {k: list(v) for k, v in bounds.items()}

# ---------- 2. domain-internal RMSDs ----------
# Boltz numbering: chain A residues 1..489 (verify); B/C likewise start at their
# template ranges? Boltz PDBs usually renumber from 1. Use index alignment.
def idx_map(boltz_ca, crystal_ca, n):
    """Align Boltz CA (sorted keys) with crystal CA (sorted keys) by order index."""
    bk = sorted(boltz_ca)
    ck = sorted(crystal_ca)
    m = min(len(bk), len(ck))
    return [(bk[i], ck[i]) for i in range(m)]


cH = read_chain(os.path.join(R, 'inputs/3wd5.pdb'), 'H')
cL = read_chain(os.path.join(R, 'inputs/3wd5.pdb'), 'L')
cTNF = read_chain(os.path.join(R, 'inputs/3wd5.pdb'), 'A')
c8H = read_chain(os.path.join(R, 'inputs/8j6f.pdb'), 'H')
c8L = read_chain(os.path.join(R, 'inputs/8j6f.pdb'), 'L')
c8I = read_chain(os.path.join(R, 'inputs/8j6f.pdb'), 'I')
c1n = read_chain(os.path.join(R, 'inputs/1n26.pdb'), 'A')

vlA, vhA = bounds['AdaVL'], bounds['AdaVH']
tVH, tVL = bounds['TociVH'], bounds['TociVL']

internal = {}
for tag, (blo, bhi), crystal in [
        ('AdaVH_vs_3wd5H', (vhA[0], vhA[1]), ca(cH)),
        ('AdaVL_vs_3wd5L', (vlA[0], vlA[1]), ca(cL)),
        ('TociVH_vs_8j6fH', (tVH[0], tVH[1]), ca(c8H)),
        ('TociVL_vs_8j6fL', (tVL[0], tVL[1]), ca(c8L)),
        ('TNF_vs_3wd5A', (None, None), ca(cTNF)),
        ('IL6R_vs_1n26A', (None, None), ca(c1n))]:
    bca = ca(bA if tag.startswith(('Ada', 'Toci')) else (bB if tag.startswith('TNF') else bC), blo, bhi)
    pairs = idx_map(bca, crystal, None)
    if not pairs:
        internal[tag] = {'error': 'no CA overlap'}
        continue
    P = np.array([bca[i] for i, _ in pairs])
    Q = np.array([crystal[j] for _, j in pairs])
    rmsd, _ = kabsch(P, Q)
    internal[tag] = {'n_CA': len(pairs), 'rmsd_A': round(rmsd, 2)}
report['domain_internal_rmsd'] = internal

# ---------- 3. relative interface geometry ----------
# Ada arm: superpose Boltz (VH+VL) CA onto crystal (H+L) CA by index; transform
# Boltz TNF; compare vs crystal TNF CA (index-aligned, both 152 res).
def arm_superpose(boltz_domains, crystal_chains):
    P, Q = [], []
    for (blo, bhi), ch in zip(boltz_domains, crystal_chains):
        bca = ca(bA, blo, bhi)
        cca = ca(ch)
        bk, ck = sorted(bca), sorted(cca)
        for i in range(min(len(bk), len(ck))):
            P.append(bca[bk[i]])
            Q.append(cca[ck[i]])
    return kabsch(np.array(P), np.array(Q))


# 3a. Ada:TNF
rmsd_ada, tf_ada = arm_superpose([(vhA[0], vhA[1]), (vlA[0], vlA[1])], [cH, cL])
bTNF_ca = ca(bB)
cTNF_ca = ca(cTNF)
bk, ck = sorted(bTNF_ca), sorted(cTNF_ca)
n = min(len(bk), len(ck))
devs = [np.linalg.norm(tf_ada(bTNF_ca[bk[i]]) - cTNF_ca[ck[i]]) for i in range(n)]
report['ada_tnf_relative'] = {
    'arm_rmsd_A': round(rmsd_ada, 2),
    'tnf_dev_median_A': round(float(np.median(devs)), 2),
    'tnf_dev_p90_A': round(float(np.percentile(devs, 90)), 2),
    'n': n,
    'interpretation': 'Boltz TNF CA deviation after placing Boltz Ada arm on crystal Ada arm',
}

# 3b. Toci:IL-6R — crystal reference is 8J6F (H+L+I fragment); Boltz IL-6R is
# full 1N26, so compare only the fragment region (8J6F I res 215-309 -> 1N26 196-290).
rmsd_toci, tf_toci = arm_superpose([(tVH[0], tVH[1]), (tVL[0], tVL[1])], [c8H, c8L])
bIL_ca = ca(bC)          # Boltz IL-6R, index-aligned to 1N26 A (1..299)
cIL_ca = ca(c1n)         # 1N26 A 1..299
bk, ck = sorted(bIL_ca), sorted(cIL_ca)
nI = min(len(bk), len(ck))
# fragment region in 1N26 numbering: 8J6F I 215-309 -> minus 19 -> 196-290
frag = [i for i in range(nI) if 196 <= ck[i] <= 290]
devsI = [np.linalg.norm(tf_toci(bIL_ca[bk[i]]) - cIL_ca[ck[i]]) for i in frag]
report['toci_il6r_relative'] = {
    'arm_rmsd_A': round(rmsd_toci, 2),
    'il6r_fragment_dev_median_A': round(float(np.median(devsI)), 2) if devsI else None,
    'il6r_fragment_dev_p90_A': round(float(np.percentile(devsI, 90)), 2) if devsI else None,
    'n_fragment_CA': len(frag),
    'note': '8J6F-I fragment maps to 1N26 196-290 (offset -19, superposition RMSD 0.89 A)',
}

# ---------- 4. contact-pattern Jaccard ----------
def contact_respairs(atoms1, atoms2, cutoff=4.5):
    X1 = np.array([a[3] for a in atoms1])
    X2 = np.array([a[3] for a in atoms2])
    tree = cKDTree(X2)
    pairs = set()
    for i, lst in enumerate(tree.query_ball_point(X1, cutoff)):
        for j in lst:
            pairs.add((atoms1[i][1], atoms2[j][1]))  # (resname1, resname2) ignoring numbering
    return pairs


def jac(a, b):
    return round(len(a & b) / max(1, len(a | b)), 2)


ada_arm = [a for a in bA if vlA[0] <= a[0] <= vhA[1] and not (vhA[1] < a[0] < tVH[0])]
toci_arm = [a for a in bA if tVH[0] <= a[0] <= tVL[1]]
cr_ada_tnf = contact_respairs(cH + cL, cTNF)
bo_ada_tnf = contact_respairs(ada_arm, bB)
cr_toci_il = contact_respairs(c8H + c8L, c8I)
bo_toci_il = contact_respairs(toci_arm, bC)
report['contact_jaccard'] = {
    'ada_tnf': {'boltz_pairs': len(bo_ada_tnf), 'crystal_pairs': len(cr_ada_tnf), 'jaccard': jac(bo_ada_tnf, cr_ada_tnf)},
    'toci_il6r': {'boltz_pairs': len(bo_toci_il), 'crystal_pairs': len(cr_toci_il), 'jaccard': jac(bo_toci_il, cr_toci_il)},
    'note': 'resname-level pairs (numbering ignored); fragment-only reference for toci_il6r',
}

# ---------- 5. clash scan ----------
all_atoms = bA + bB + bC
xyz = np.array([a[3] for a in all_atoms])
nA, nB = len(bA), len(bB)
chain_of = np.array([0] * nA + [1] * nB + [2] * len(bC))
tree = cKDTree(xyz)
pairs = tree.query_pairs(2.6)
inter = [(i, j) for i, j in pairs if chain_of[i] != chain_of[j]]
intra_far = [(i, j) for i, j in pairs if chain_of[i] == chain_of[j] and abs(i - j) > 4]
report['clashes_lt_2.6A'] = {'interchain': len(inter), 'intrachain_seqsep_gt4': len(intra_far)}
report['clash_examples'] = [
    {'i': f'{all_atoms[i][1]}{all_atoms[i][0]}(ch{chain_of[i]})',
     'j': f'{all_atoms[j][1]}{all_atoms[j][0]}(ch{chain_of[j]})',
     'd_A': round(float(np.linalg.norm(xyz[i] - xyz[j])), 2)}
    for i, j in (inter + intra_far)[:8]]

# ---------- 6. pLDDT ----------
try:
    pl = np.load(os.path.join(PRED_DIR, 'plddt_ternary_code1_model_0.npz'))
    plddt = pl[list(pl.keys())[0]]
    rep = {'per_chain_mean': {c: round(float(plddt[i].mean()), 1) for i, c in enumerate('ABC')},
           'regions': {}}
    for name, (lo, hi) in bounds.items():
        seg = plddt[0][lo - 1:hi]
        rep['regions'][name] = round(float(seg.mean()), 1)
    report['plddt'] = rep
except Exception as e:
    report['plddt_error'] = str(e)

with open(os.path.join(OUT, 'boltz_ternary_validation.json'), 'w') as fh:
    json.dump(report, fh, indent=1, default=str)
print(json.dumps(report, indent=1, default=str))