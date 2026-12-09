#!/usr/bin/env python3
"""Compute model-vs-crystal interface RMSD for a Boltz2 prediction.

Usage: python3 boltz2_vs_crystal.py <model_pdb> <crystal_pdb> <chainA> <chainB> <model_offset>
  model_offset: crystal residue number = model residue number + offset (e.g. 236 for 1-based model -> 237-based crystal)
"""
import sys
import numpy as np
from Bio.PDB.PDBParser import PDBParser

PROT = set('ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL'.split())

def load(path):
    st = PDBParser(QUIET=True).get_structure('s', path)
    for m in st.get_models():
        return m

def chain_residues(model, cid):
    out = []
    for r in model[cid]:
        if r.id[0] == ' ':
            out.append((r.id[1], r))
    return out

def interface_residues(chA, chB, lo=340, hi=412, cutoff=8.0):
    Batoms = np.array([a.coord for _, r in chB for a in r])
    out = []
    for num, r in chA:
        if r.get_resname() not in PROT:
            continue
        if num < lo or num > hi:
            continue
        for a in r:
            if np.min(np.sqrt(np.sum((Batoms - a.coord) ** 2, axis=1))) < cutoff:
                out.append((num, r))
                break
    return out

def kabsch(P, Q):
    """Return R, t such that (R @ P[i] + t) aligns P to Q."""
    pm, qm = P.mean(axis=0), Q.mean(axis=0)
    Pc, Qc = P - pm, Q - qm
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    t = qm - (R @ pm)
    return R, t

def main():
    model_path, crystal_path, ca_id, cb_id, offset = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
    crystal = load(crystal_path)
    model = load(model_path)

    crA, crB = chain_residues(crystal, ca_id), chain_residues(crystal, cb_id)
    moA, moB = chain_residues(model, ca_id), chain_residues(model, cb_id)
    moA_map = {n + offset: r for n, r in moA}
    moB_map = {n + offset: r for n, r in moB}

    iface = interface_residues(crA, crB)
    print(f"crystal interface residues (chain {ca_id}, {lo if False else 340}-{412}, 8A): {len(iface)}")

    pairs = [(n, r, moA_map[n]) for n, r in iface if n in moA_map]
    print(f"matched pairs: {len(pairs)}")
    if not pairs:
        print("no matched pairs; abort")
        return

    P = np.array([r['CA'].coord for _, r, _ in pairs])
    Q = np.array([m['CA'].coord for _, _, m in pairs])
    R, t = kabsch(P, Q)

    bb_d = []
    per_res = {}
    for n, r, m in pairs:
        ds = []
        for name in ('N', 'CA', 'C'):
            if name in r and name in m:
                d = np.linalg.norm(r[name].coord - (R @ m[name].coord + t))
                bb_d.append(d)
                ds.append(d)
        per_res[n] = ds
    bb = np.array(bb_d)
    ca = np.array([np.linalg.norm(r['CA'].coord - (R @ m['CA'].coord + t)) for _, r, m in pairs])
    print(f"CA RMSD: {np.sqrt(np.mean(ca**2)):.3f} A")
    print(f"backbone(N,CA,C) RMSD: mean {bb.mean():.3f} min {bb.min():.3f} max {bb.max():.3f} (n={len(bb)} atoms)")
    worst = sorted(per_res.items(), key=lambda kv: -np.mean(kv[1]))[:5]
    print("worst residues:", [(n, round(float(np.mean(v)), 2)) for n, v in worst])
    # interface residue RMSD stats
    res_rmsd = {n: float(np.sqrt(np.mean(np.array(v) ** 2))) for n, v in per_res.items()}
    vals = list(res_rmsd.values())
    print(f"per-residue RMSD: mean {np.mean(vals):.3f} min {np.min(vals):.3f} max {np.max(vals):.3f}")

if __name__ == '__main__':
    main()
