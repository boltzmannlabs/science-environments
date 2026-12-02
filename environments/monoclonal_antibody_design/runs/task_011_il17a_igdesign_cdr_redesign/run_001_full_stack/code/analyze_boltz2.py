#!/usr/bin/env python3
"""Analyze Boltz2 Fv predictions for task_011.

For each of the 13 panel members:
  1. Verify the modelled sequences equal the submitted VH/VL (exact, both chains).
  2. Per-residue confidence = PDB B-factor (Boltz2 writes pLDDT there).
  3. scRMSD vs the 6PPG crystal reference Fv (chains H 1-123, L 1-108):
       - superpose on Fv framework backbone (N, CA, C, O) excluding all CDRs
         (VH masks 26-33, 51-58, 97-112; VL masks 24-34, 50-56, 89-97),
       - report RMSD over HCDR1, HCDR2, HCDR3, HCDR123 and whole-Fv backbone
         in the reference (superposed) frame.
Outputs results/raw/boltz2_metrics.json.
"""
import json
import os

import numpy as np

TASK = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign"
RAW = os.path.join(TASK, "results", "raw")
STRUCT = os.path.join(TASK, "results", "structures")
REF_PDB = os.path.join(TASK, "inputs", "6ppg.pdb")

T2O = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E',
       'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F',
       'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}
BB = ["N", "CA", "C", "O"]

VH_LEN, VL_LEN = 123, 108
VH_CDR = {"hcdr1": (26, 33), "hcdr2": (51, 58), "hcdr3": (97, 112)}  # 1-based inclusive
VL_CDR = {"lcdr1": (24, 34), "lcdr2": (50, 56), "lcdr3": (89, 97)}


def parse(path):
    chains = {}
    for line in open(path):
        if line.startswith("ATOM"):
            rn = line[22:27]
            ch = line[21]
            resn = line[17:20].strip()
            if resn not in T2O:
                continue
            atom = line[12:16].strip()
            if atom not in BB:
                continue
            xyz = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
            b = float(line[60:66])
            chains.setdefault(ch, {}).setdefault(rn, {"aa": T2O[resn], "atoms": {}, "b": []})
            chains[ch][rn]["atoms"][atom] = xyz
            chains[ch][rn]["b"].append(b)
    return chains


def ordered_res(chains, ch, n):
    keys = sorted(chains[ch].keys(), key=lambda k: (int("".join(c for c in k if c.isdigit() or c == "-")), k))
    keys = keys[:n]  # variable domain = first n residues (verified 1-based prefixes)
    assert len(keys) == n, (ch, len(keys), n)
    return keys


def coords_matrix(res_dict, keys):
    out, bvals, seq = [], [], []
    for k in keys:
        r = res_dict[k]
        for a in BB:
            out.append(r["atoms"][a])
        bvals.append(sum(r["b"]) / len(r["b"]))
        seq.append(r["aa"])
    return np.array(out), bvals, "".join(seq)


def kabsch_transform(P, Q, mask):
    """Fit P onto Q on masked subset; return transform applied to all of P."""
    Pc, Qc = P[mask].mean(axis=0), Q[mask].mean(axis=0)
    H = (P[mask] - Pc).T @ (Q[mask] - Qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    return (R @ (P - Pc).T).T + Qc


def kabsch(P, Q):
    return kabsch_transform(P, Q, np.ones(len(P), dtype=bool))


def rmsd(P, Q):
    return float(np.sqrt(((P - Q) ** 2).sum(axis=1).mean()))


# Reference: 6PPG chains H (1-123), L (1-108); sequential order (native numbering 1..N)
ref = parse(REF_PDB)
refH_keys = ordered_res(ref, "H", VH_LEN)
refL_keys = ordered_res(ref, "L", VL_LEN)
refH, _, refH_seq = coords_matrix(ref["H"], refH_keys)
refL, _, refL_seq = coords_matrix(ref["L"], refL_keys)
refFV = np.vstack([refH, refL])

panel = json.load(open(os.path.join(RAW, "boltz2_panel.json")))

# framework fit mask (True = used for superposition)
def fw_mask(chain, n):
    m = np.ones(n, dtype=bool)
    if chain == "H":
        for s, e in VH_CDR.values():
            m[s - 1:e] = False
    else:
        for s, e in VL_CDR.values():
            m[s - 1:e] = False
    # repeat per residue for 4 atoms
    return np.repeat(m, 4)

fwH, fwL = fw_mask("H", VH_LEN), fw_mask("L", VL_LEN)
fit_mask = np.concatenate([fwH, fwL])

def region_mask(chain, name, n):
    m = np.zeros(n, dtype=bool)
    if chain == "H":
        s, e = VH_CDR[name]
        m[s - 1:e] = True
    return np.repeat(m, 4)

hcdr1_m = region_mask("H", "hcdr1", VH_LEN)
hcdr2_m = region_mask("H", "hcdr2", VH_LEN)
hcdr3_m = region_mask("H", "hcdr3", VH_LEN)
hcdr123_m = hcdr1_m | hcdr2_m | hcdr3_m

results = {}
for p in panel["panel"]:
    mid = p["id"]
    path = os.path.join(STRUCT, mid + ".pdb")
    m = parse(path)
    # Boltz2 chains: A (first seq=VH), B (second=VL)
    chs = sorted(m.keys(), key=lambda c: min(int("".join(x for x in k if x.isdigit()) or 0) for k in m[c]))
    assert len(chs) == 2, (mid, chs)
    a, b = chs[0], chs[1]
    akeys = sorted(m[a].keys(), key=lambda k: int("".join(x for x in k if x.isdigit()) or 0))
    bkeys = sorted(m[b].keys(), key=lambda k: int("".join(x for x in k if x.isdigit()) or 0))
    mA, bA, seqA = coords_matrix(m[a], akeys)
    mB, bB, seqB = coords_matrix(m[b], bkeys)
    # identity check: exact VH/VL
    ok_vh = seqA == p["vh"]
    ok_vl = seqB == p["vl"]
    assert ok_vh and ok_vl, (mid, len(seqA), len(seqB), ok_vh, ok_vl)
    FV = np.vstack([mA, mB])
    # superpose framework
    FVt = kabsch_transform(FV, refFV, fit_mask)
    # split back
    Ht = FVt[: mA.shape[0]]
    # metrics in reference frame
    def seg(mo):
        return rmsd(Ht[mo], refH[mo])
    plddt_vh = float(np.mean(bA))
    plddt_vl = float(np.mean(bB))
    results[mid] = {
        "vh_plddt": round(plddt_vh, 2), "vl_plddt": round(plddt_vl, 2),
        "hcdr1_scrmsd": round(seg(hcdr1_m), 4),
        "hcdr2_scrmsd": round(seg(hcdr2_m), 4),
        "hcdr3_scrmsd": round(seg(hcdr3_m), 4),
        "hcdr123_scrmsd": round(seg(hcdr123_m), 4),
        "fv_scrmsd": round(rmsd(FVt, refFV), 4),
        "sequence_verified": True,
    }

out = {
    "protocol": {
        "reference": "6PPG experimental Fv (H 1-123, L 1-108), backbone N/CA/C/O",
        "superposition": "single Kabsch fit on VH+VL framework excluding CDRs",
        "regions_A": "scRMSD per region in the fitted frame",
        "plddt": "mean per-residue B-factor (Boltz2 pLDDT*100) over chain",
    },
    "results": results,
}
json.dump(out, open(os.path.join(RAW, "boltz2_metrics.json"), "w"), indent=1)
for mid, r in sorted(results.items(), key=lambda kv: kv[1]["fv_scrmsd"]):
    print(f"{mid:24s} H1 {r['hcdr1_scrmsd']:.4f} H2 {r['hcdr2_scrmsd']:.4f} H3 {r['hcdr3_scrmsd']:.4f} H123 {r['hcdr123_scrmsd']:.4f} Fv {r['fv_scrmsd']:.4f} pLDDT {r['vh_plddt']}")
print("saved", os.path.join(RAW, "boltz2_metrics.json"))
