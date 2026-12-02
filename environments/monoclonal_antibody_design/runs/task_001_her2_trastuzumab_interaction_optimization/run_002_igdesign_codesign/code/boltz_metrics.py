"""Shared Boltz2 output parsing + retention/geometry metrics (S6/S7 helpers).

Namespace: 1n8z_deposited_sequential.
Crystal targets (frozen in prep_manifest.json): 19-residue <5A HER2 set, 47 contact pairs,
3 epitope loops (C557-561, C570-573, C593-605) with CDR correspondence per AG-009.
Metric A: recall = |pred HER2 <5A set ∩ crystal 19| / 19
Metric B: per-loop retention (fraction of loops with >=1 contact from corresponding CDRs)
Metric C: contact-pair recovery = |pred pairs ∩ crystal 47 pairs| / 47 (pairs as
         (antibody_residue, HER2_residue) with CDR-side positions restricted to the mask)
Metric D: antibody-chain CA RMSD after superposing HER2 (581 modelled residues) on crystal.
Clashes: heavy-atom pairs <2.2 A across the antibody-HER2 interface (non-bonded, |i-j|>1
         within chain excluded via same-chain check).
"""
import json
import numpy as np
from pathlib import Path

AA3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}


def parse_pdb_atoms(path):
    """Return list of (chain, resnum, icode, aa1, atom_name, x, y, z)."""
    atoms = []
    for l in open(path):
        if l.startswith("ATOM") or l.startswith("HETATM" if False else "ATOM"):
            atoms.append((l[21], int(l[22:26]), l[26], AA3.get(l[17:20].strip(), "X"), l[12:16].strip(),
                          float(l[30:38]), float(l[38:46]), float(l[46:54])))
    return atoms


def parse_pdb_as_seqres(path):
    """Ordered residue list per chain from ATOM records (Boltz outputs renumber 1..N)."""
    chains = {}
    order = {}
    for l in open(path):
        if not l.startswith("ATOM"):
            continue
        c, n = l[21], int(l[22:26])
        key = (c, n)
        if key not in order:
            order[key] = len(chains.setdefault(c, []))
            chains[c].append({"resnum": n, "aa": AA3.get(l[17:20].strip(), "X")})
    return chains


def interface_contacts(atoms, chains_a, chains_b, cutoff=5.0):
    """Any-heavy-atom contact residue sets between two chain groups.
    Returns (residues_a, residues_b, pairs) where residues are (chain, resnum) and
    pairs are ((chain_a, resnum_a), (chain_b, resnum_b))."""
    a = [x for x in atoms if x[0] in chains_a]
    b = [x for x in atoms if x[0] in chains_b]
    seta, setb, pairs = set(), set(), set()
    bax = np.array([[x[5], x[6], x[7]] for x in b])
    for ca, na, _, _, _, xa, ya, za in a:
        d = np.sqrt(((bax - [xa, ya, za]) ** 2).sum(1))
        for j in np.where(d < cutoff)[0]:
            cb, nb = b[j][0], b[j][1]
            seta.add((ca, na)); setb.add((cb, nb)); pairs.add(((ca, na), (cb, nb)))
    return seta, setb, pairs


def kabsch_rmsd(P, Q):
    """CA RMSD after optimal superposition of P onto Q (both N x 3)."""
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    Pr = Pc @ R
    return float(np.sqrt(((Pr - Qc) ** 2).sum(1).mean()))


def clash_count(atoms, chains_a, chains_b, cutoff=2.2):
    """Non-bonded heavy-atom clashes (<cutoff A) between two chain groups;
    excludes same-residue and bonded-neighbor (same chain, |resnum diff|<=1) pairs."""
    a = [x for x in atoms if x[0] in chains_a and x[4] != "H" and not x[4].startswith("H")]
    b = [x for x in atoms if x[0] in chains_b and x[4] != "H" and not x[4].startswith("H")]
    bax = np.array([[x[5], x[6], x[7]] for x in b])
    n = 0
    for ca, na, _, _, _, xa, ya, za in a:
        d = np.sqrt(((bax - [xa, ya, za]) ** 2).sum(1))
        for j in np.where(d < cutoff)[0]:
            cb, nb = b[j][0], b[j][1]
            if ca == cb and abs(na - nb) <= 1:
                continue
            n += 1
    return n


def parse_confidence(json_path):
    d = json.load(open(json_path))
    out = {"iptm": d.get("iptm"), "ptm": d.get("ptm"), "complex_plddt": d.get("complex_plddt"),
           "complex_iplddt": d.get("complex_iplddt"), "confidence_score": d.get("confidence_score"),
           "complex_pde": d.get("complex_pde"), "complex_ipde": d.get("complex_ipde"),
           "pair_chains_iptm": d.get("pair_chains_iptm"), "chains_ptm": d.get("chains_ptm")}
    return out


def parse_plddt_npz(npz_path, chain_lengths, chain_order):
    """Mean pLDDT per chain and per declared mask window (indices into chain order)."""
    z = np.load(npz_path)
    arr = z["plddt"] if "plddt" in z else z[list(z.keys())[0]]
    # boltz plddt arrays: (n_models, n_res) concatenated in chain order
    arr = arr.reshape(-1)
    out, off = {}, 0
    for ch, n in chain_order:
        out[ch] = float(arr[off:off + n].mean())
        off += n
    return out


def mask_window_plddt(npz_path, chain, chain_len_map, windows_deposited):
    """Mean pLDDT over declared mask positions for one chain.
    Boltz outputs renumber each chain 1..N sequentially, matching deposited 1..N for
    the Fv chains (verified: no gaps), so deposited numbering == output numbering."""
    z = np.load(npz_path)
    arr = z["plddt"] if "plddt" in z else z[list(z.keys())[0]]
    arr = arr.reshape(-1)
    off = 0
    for ch, n in chain_len_map:
        if ch == chain:
            vals = []
            for a, b in windows_deposited:
                vals.extend(arr[off + a - 1: off + b].tolist())
            return float(np.mean(vals))
        off += n
    raise KeyError(chain)
