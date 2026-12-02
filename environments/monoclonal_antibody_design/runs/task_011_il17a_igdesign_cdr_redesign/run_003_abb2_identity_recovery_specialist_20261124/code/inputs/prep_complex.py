#!/usr/bin/env python3
"""Prepare complex_hlf_6ppg.pdb for task_011.

Extracts chains H (VH 1-123), L (VL 1-108) and F (IL-17F functional antigen,
109 residues) from inputs/6ppg.pdb, verifies the CSV VH/VL sequences exactly,
writes SEQRES + ATOM + TER records in H, L, F order.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "6ppg.pdb")
OUT = os.path.join(HERE, "complex_hlf_6ppg.pdb")

T2O = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q',
       'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I', 'LEU': 'L', 'LYS': 'K',
       'MET': 'M', 'PHE': 'F', 'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W',
       'TYR': 'Y', 'VAL': 'V'}
O2T = {v: k for k, v in T2O.items()}

VH = ("EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGR"
      "FTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS")
VL = ("EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRATGIPARFSGSGS"
      "GTDFTLTISSLEPEDFAVYYCQQRSNWPPATFGGGTKVEIK")
H_DOM, L_DOM = 123, 108

# CDR sanity on the CSV VH (0-based slices)
assert VH[25:33] == "GFTFDDYA", VH[25:33]
assert VH[50:58] == "INWSSGGI", VH[50:58]
assert VH[96:112] == "ARDIGGFGEFYWNFGL", VH[96:112]
assert VH.endswith("LVTVSS") and VL.endswith("GTKVEIK")
assert len(VH) == H_DOM and len(VL) == L_DOM, (len(VH), len(VL))

chains = {}
for line in open(SRC):
    if line.startswith("ATOM"):
        ch = line[21]
        if ch in "HLF":
            key = line[22:27]
            chains.setdefault(ch, {}).setdefault(key, []).append(line.rstrip("\n"))

hkeys = list(chains["H"].keys())
lkeys = list(chains["L"].keys())
fkeys = list(chains["F"].keys())


def seqof(keys, ch):
    s = ""
    for k in keys:
        rn = chains[ch][k][0][17:20].strip()
        s += T2O.get(rn, "X")
    return s


assert seqof(hkeys, "H")[:H_DOM] == VH, "VH mismatch vs 6PPG chain H"
assert seqof(lkeys, "L")[:L_DOM] == VL, "VH mismatch vs 6PPG chain L"
fseq = seqof(fkeys, "F")

lines = []


def seqres(ch, seq):
    for i in range(0, len(seq), 13):
        chunk = seq[i:i + 13]
        lines.append(f"SEQRES {i//13+1:3d} {ch} {len(seq):4d}  "
                     + " ".join(O2T[a] for a in chunk))


for ch, seq in (("H", VH), ("L", VL), ("F", fseq)):
    seqres(ch, seq)

atom_count = 0
for ch, keys in (("H", hkeys[:H_DOM]), ("L", lkeys[:L_DOM]), ("F", fkeys)):
    for k in keys:
        for l in chains[ch][k]:
            lines.append(l)
            atom_count += 1
    lines.append("TER")

lines.append("END")
with open(OUT, "w") as f:
    f.write("\n".join(lines) + "\n")

print("atoms:", atom_count, "| H", H_DOM, "L", L_DOM, "F", len(fkeys))
print("sha256:", hashlib.sha256(open(OUT, 'rb').read()).hexdigest())
