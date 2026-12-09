#!/usr/bin/env python3
"""Residue-level interface analysis: Boltz-2 ternary vs crystallographic references.

Maps crystal contact residues into construct numbering and compares CDR usage:
  AdaVH: 3WD5 H res r -> construct 120+r
  AdaVL: 3WD5 L res r -> construct 1+r
  TociVH: 8J6F H res r -> construct 245+r
  TociVL: 8J6F L res r -> construct 376+r
  TNF:   Boltz B res i -> 3WD5 A res 5+i   (inverse: 3WD5 A res r -> Boltz B r-5)
  IL-6R: Boltz C res i == 1N26 A res i

Usage: python interface_analysis.py <RUNS_DIR> <RES_DIR>
Writes: <RES_DIR>/analysis/interface_boltz_vs_crystal.json
"""
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

R = sys.argv[1]
RES = sys.argv[2]
OUT = os.path.join(RES, 'analysis')
os.makedirs(OUT, exist_ok=True)
PRED = os.path.join(RES, 'raw/boltz2_ternary_code1/boltz_results_ternary_code1/predictions/ternary_code1')
BOLTZ = os.path.join(PRED, 'ternary_code1_model_0.pdb')

# Kabat CDR windows (residue numbers within each variable domain, 1-based)
CDR = {
    'VH': {'CDR1': (31, 35), 'CDR2': (50, 65), 'CDR3': (95, 102)},
    'VL': {'CDR1': (24, 34), 'CDR2': (50, 56), 'CDR3': (89, 97)},
}


def read_chain(pdb, cid, maxres=None):
    atoms = []
    for line in open(pdb):
        if line.startswith(('ATOM', 'HETATM')) and line[21] == cid:
            an = line[12:16].strip()
            el = line[76:78].strip() or (an[0] if an[0] in 'CNOS' else 'C')
            if el == 'H':
                continue
            rn = int(line[22:26])
            if maxres is not None and rn > maxres:
                continue
            atoms.append((rn, line[17:20].strip(), an,
                          np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]), el))
    return atoms


def contacts(atoms1, atoms2, cutoff=4.5):
    """Set of (resnum1, resname1) touching atoms2."""
    X1 = np.array([a[3] for a in atoms1])
    X2 = np.array([a[3] for a in atoms2])
    tree = cKDTree(X2)
    hit = set()
    for i, lst in enumerate(tree.query_ball_point(X1, cutoff)):
        if lst:
            hit.add((atoms1[i][0], atoms1[i][1]))
    return {r[0]: r[1] for r in hit}


def cdr_class(dom, resnum):
    for c, (lo, hi) in CDR[dom].items():
        if lo <= resnum <= hi:
            return c
    return 'FR'


report = {}

bA = read_chain(BOLTZ, 'A')
bB = read_chain(BOLTZ, 'B')
bC = read_chain(BOLTZ, 'C')
c3H = read_chain(f'{R}/inputs/3wd5.pdb', 'H', maxres=121)   # VH only (CH1 = 122-219)
c3L = read_chain(f'{R}/inputs/3wd5.pdb', 'L', maxres=107)   # VL only (CL = 108-213)
c3A = read_chain(f'{R}/inputs/3wd5.pdb', 'A')
c8H = read_chain(f'{R}/inputs/8j6f.pdb', 'H', maxres=119)   # VH only (CH1 starts 120)
c8L = read_chain(f'{R}/inputs/8j6f.pdb', 'L', maxres=107)   # VL only (CL = 108-209)
c8I = read_chain(f'{R}/inputs/8j6f.pdb', 'I')

# ---------- Boltz interfaces ----------
ada_arm = [a for a in bA if 2 <= a[0] <= 241]     # Met excluded; AdaVL+linker+AdaVH
toci_arm = [a for a in bA if 246 <= a[0] <= 483]  # TociVH+(G2S)4+TociVL
his_tag = [a for a in bA if 484 <= a[0] <= 489]

bo_ada_tnf = contacts(ada_arm, bB)
bo_toci_il = contacts(toci_arm, bC)
bo_ada_il = contacts(ada_arm, bC)
bo_toci_tnf = contacts(toci_arm, bB)
bo_his_il = contacts(his_tag, bC)
bo_ada_toci = contacts(ada_arm, toci_arm)
report['boltz_interfaces'] = {
    'ada_tnf_n': len(bo_ada_tnf),
    'toci_il6r_n': len(bo_toci_il),
    'ada_il6r_cross_n': len(bo_ada_il),
    'toci_tnf_cross_n': len(bo_toci_tnf),
    'histag_il6r_n': len(bo_his_il),
    'ada_toci_arm_contact_n': len(bo_ada_toci),
}

# ---------- crystal interfaces (mapped to construct numbering) ----------
cr_ada_tnf_H = contacts(c3H, c3A)   # 3WD5 H res r -> construct 120+r
cr_ada_tnf_L = contacts(c3L, c3A)   # 3WD5 L res r -> construct 1+r
cr_toci_il_H = contacts(c8H, c8I)   # 8J6F H r -> construct 245+r ; I r -> 1N26 r-19
cr_toci_il_L = contacts(c8L, c8I)

# map crystal->construct, TNF/IL6R numbering to Boltz numbering
def mapH(r): return 120 + r
def mapL3(r): return 1 + r
def mapH8(r): return 245 + r
def mapL8(r): return 376 + r

cr_ada_tnf = {}
for r in cr_ada_tnf_H:
    cr_ada_tnf[mapH(r)] = ('VH', r)
for r in cr_ada_tnf_L:
    cr_ada_tnf[mapL3(r)] = ('VL', r)
cr_toci_il = {}
for r in cr_toci_il_H:
    cr_toci_il[mapH8(r)] = ('VH', r)
for r in cr_toci_il_L:
    cr_toci_il[mapL8(r)] = ('VL', r)

# Boltz contact residues annotated with domain class
def annotate(boltz_contacts, dom_ranges):
    out = {}
    for r, (dom, orig) in dom_ranges.items():
        pass
    return out

bo_ada_annot = {}
for r, rn in bo_ada_tnf.items():
    if 121 <= r <= 241:
        dom, orig = 'VH', r - 120
    elif 2 <= r <= 108:
        dom, orig = 'VL', r - 1
    else:
        dom, orig = 'LNK', r
    bo_ada_annot[r] = (dom, orig, rn)

bo_toci_annot = {}
for r, rn in bo_toci_il.items():
    if 246 <= r <= 364:
        dom, orig = 'VH', r - 245
    elif 377 <= r <= 483:
        dom, orig = 'VL', r - 376
    else:
        dom, orig = 'LNK', r
    bo_toci_annot[r] = (dom, orig, rn)

cr_ada_annot = {r: (d, o, None) for r, (d, o) in cr_ada_tnf.items()}
cr_toci_annot = {r: (d, o, None) for r, (d, o) in cr_toci_il.items()}


def summarize(bo, cr, tag):
    bo_set = set(bo)
    cr_set = set(cr)
    inter = bo_set & cr_set

    def is_cdr_bo(r):
        d, o, _ = bo[r]
        return d in ('VH', 'VL') and cdr_class(d, o) != 'FR'

    def is_cdr_cr(r):
        d, o, _ = cr[r]
        return d in ('VH', 'VL') and cdr_class(d, o) != 'FR'

    rep = {
        'boltz_n': len(bo_set), 'crystal_n': len(cr_set), 'shared_n': len(inter),
        'jaccard': round(len(inter) / max(1, len(bo_set | cr_set)), 2),
        'boltz_cdr_residues': sorted([r for r in bo_set if is_cdr_bo(r)]),
        'crystal_cdr_residues': sorted([r for r in cr_set if is_cdr_cr(r)]),
        'shared_cdr_residues': sorted([r for r in inter if is_cdr_bo(r) and is_cdr_cr(r)]),
        'boltz_only': sorted(bo_set - cr_set)[:40],
        'crystal_only': sorted(cr_set - bo_set)[:40],
    }
    report[tag] = rep


summarize(bo_ada_annot, cr_ada_annot, 'ada_tnf_interface')
summarize(bo_toci_annot, cr_toci_annot, 'toci_il6r_interface')

# ---------- CDR-level breakdown for Boltz interfaces ----------
def cdr_breakdown(bo, tag):
    d = {}
    for r, (dom, orig, rn) in bo.items():
        if dom in ('VH', 'VL'):
            c = cdr_class(dom, orig)
            d.setdefault(c, []).append(r)
    report[tag + '_cdr_breakdown'] = {k: sorted(v) for k, v in d.items()}


cdr_breakdown(bo_ada_annot, 'ada_tnf')
cdr_breakdown(bo_toci_annot, 'toci_il6r')

# ---------- pLDDT (flat 940,) ----------
pl = np.load(os.path.join(PRED, 'plddt_ternary_code1_model_0.npz'))['plddt']
rep = {
    'chainA_mean': round(float(pl[:489].mean()), 3),
    'chainB_mean': round(float(pl[489:641].mean()), 3),
    'chainC_mean': round(float(pl[641:940].mean()), 3),
    'regions': {},
}
bounds = {'Met': (1, 1), 'AdaVL': (2, 108), 'G4S3': (109, 120), 'AdaVH': (121, 241),
          'G4S': (242, 245), 'TociVH': (246, 364), 'G2S4': (365, 376), 'TociVL': (377, 483), 'H6': (484, 489)}
for name, (lo, hi) in bounds.items():
    rep['regions'][name] = round(float(pl[lo - 1:hi].mean()), 3)
report['plddt'] = rep

with open(os.path.join(OUT, 'interface_boltz_vs_crystal.json'), 'w') as fh:
    json.dump(report, fh, indent=1, default=str)

# concise stdout
print(json.dumps({k: report[k] for k in ['boltz_interfaces', 'plddt']}, indent=1))
for tag in ['ada_tnf_interface', 'toci_il6r_interface']:
    r = report[tag]
    print(f"\n{tag}: boltz={r['boltz_n']} crystal={r['crystal_n']} shared={r['shared_n']} J={r['jaccard']}")
    print('  boltz CDR res:', r['boltz_cdr_residues'])
    print('  crystal CDR res:', r['crystal_cdr_residues'])
    print('  shared CDR res:', r['shared_cdr_residues'])
for tag in ['ada_tnf_cdr_breakdown', 'toci_il6r_cdr_breakdown']:
    print(tag, json.dumps(report[tag]))