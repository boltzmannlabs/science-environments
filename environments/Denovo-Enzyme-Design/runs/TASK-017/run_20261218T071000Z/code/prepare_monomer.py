#!/usr/bin/env python3
"""Prepare the TASK-017 monomer input: chain A of 7QXR (NTF2-like de novo luciferase).

- Drops everything except chain A (assembly_mode: monomer)
- Renumbers chain A to 1..N (N=295) with plain integer numbering
- Residue at NEW sequence position 98 (1-indexed, = old resnum 108) is re-named ARG;
  ITS side-chain atoms are stripped (backbone N/CA/C/O kept) so LigandMPNN can repack it.
  All other residues keep full native coordinates (side chains retained).
"""
import os, sys, hashlib, json

SRC = "<ENV_ROOT>/tasks/TASK-017-denovo-cofactor-free-luciferase-design/work/7QXR.pdb"
DST = "<ENV_ROOT>/tasks/TASK-017-denovo-cofactor-free-luciferase-design/work/ntf2_monomer_chainA_r98_arg.pdb"
TARGET_POS = 98

with open(SRC) as f:
    lines = f.readlines()

# Parse chain A, group by old resnum preserving order
residues = {}
order = []
for ln in lines:
    if not ln.startswith("ATOM"):
        continue
    chain = ln[21]
    if chain != "A":
        continue
    resnum = int(ln[22:26])
    key = (chain, resnum)
    if key not in residues:
        residues[key] = {"resname": ln[17:20].strip(), "lines": []}
        order.append(key)
    residues[key]["lines"].append(ln)

order.sort(key=lambda k: k[1])
new_num = {key: i for i, key in enumerate(order, start=1)}

protected_key = None
for key, n in new_num.items():
    if n == TARGET_POS:
        protected_key = key
        break
print("protected residue new number:", TARGET_POS, "old resnum:", protected_key[1], "old resname:", residues[protected_key]["resname"])

out = []
for key, n in new_num.items():
    resname = residues[key]["resname"]
    is_protected = (n == TARGET_POS)
    for ln in residues[key]["lines"]:
        atom_name = ln[12:16].strip()
        if is_protected:
            if atom_name not in ("N", "CA", "C", "O"):
                continue  # strip side chain
            resname = "ARG"
        new_ln = ln[:22] + f"{n:4d}" + ln[26:]
        new_ln = new_ln[:17] + f"{resname:>3}" + new_ln[20:]
        out.append(new_ln)

with open(DST, "w") as f:
    for ln in out:
        f.write(ln)

h = hashlib.sha256(open(DST, "rb").read()).hexdigest()
print("wrote", DST, "bytes", os.path.getsize(DST), "sha256", h)

code = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLU":"E","GLN":"Q","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","VAL":"V","TRP":"W","TYR":"Y"}
seq_map = {}
for key, n in new_num.items():
    resname = residues[key]["resname"]
    if n == TARGET_POS:
        resname = "ARG"
    seq_map[n] = code[resname]
seq = "".join(seq_map[i] for i in range(1, len(seq_map)+1))
print("sequence length", len(seq), "res98:", seq[97], "res95-103:", seq[94:103])
with open("<ENV_ROOT>/tasks/TASK-017-denovo-cofactor-free-luciferase-design/work/7QXR_chainA_native.fasta", "w") as f:
    f.write(">7QXR chain A (NTF2-like luciferase), position 98 ARG-substituted (target design constraint)\n")
    f.write(seq + "\n")
