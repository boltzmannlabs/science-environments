import json, os
import numpy as np

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
DEST = f"{ROOT}/boltz2_structures"

three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def parse_chain(pdb, chain_id):
    """Return (seq, coords[N,3], atom_names) for CA atoms in order."""
    seq, xyz, anames = [], [], []
    seen = set()
    for line in open(pdb):
        if not (line.startswith("ATOM") or line.startswith("HETATM")):
            continue
        if line[21:22] != chain_id:
            continue
        atom = line[12:16].strip()
        resn = line[17:20].strip()
        resi = line[22:27].strip()
        key = (chain_id, resi, atom)
        if atom not in ("CA",):
            continue
        if key in seen:
            continue
        seen.add(key)
        aa = three2one.get(resn, "X")
        seq.append(aa)
        xyz.append((float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return "".join(seq), np.array(xyz)

def kabsch_rmsd(P, Q):
    """Superimpose P onto Q, return RMSD."""
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    Pr = (R @ Pc.T).T
    return float(np.sqrt(((Pr - Qc) ** 2).sum() / len(P))), R, P.mean(0), Q.mean(0)

def apply_transform(X, R, cP, cQ):
    return ((R @ (X - cP).T).T) + cQ

# Load reference: identify chains by length + CDR pattern (VH 214aa with TRGGPYYYYGMDV motif)
ref_dir = f"{DEST}/reference/boltz_pdb"
ref_pdb = os.path.join(ref_dir, "1_model_0.pdb")
chains = {}
for ch in "ABCDEFGHIJ":
    try:
        seq, xyz = parse_chain(ref_pdb, ch)
        if len(seq) > 0:
            chains[ch] = (seq, xyz)
    except FileNotFoundError:
        break
print("reference chains:", {c: len(s) for c, (s, _) in chains.items()})