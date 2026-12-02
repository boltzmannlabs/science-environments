#!/usr/bin/env python
"""Identify 35TL chains: H5 (VH/VL) vs PD-L1."""
import re
from collections import OrderedDict

def chain_seqs(path):
    chains = OrderedDict()
    for line in open(path):
        if line[:6] in ("ATOM  ",):
            c = line[21]
            resi = line[22:26].strip()
            rt = line[17:20].strip()
            if c not in chains: chains[c] = OrderedDict()
            if resi not in chains[c]:
                chains[c][resi] = rt
    return chains

base = "/home/boltzmann10/shared_metric_tools/prepared"
ch = chain_seqs(f"{base}/35TL.pdb")
# one-letter map
three2one = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E",
"GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P",
"SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
for c in ch:
    seq = "".join(three2one.get(r,"X") for r in ch[c].values())
    print(f"chain {c} (len {len(seq)}): {seq}")
    print()

# Known human PD-L1 V-domain (residues 19-139, UniProt P05109) signature
pdl1_sig = "MDRVLLQPAI"  # N-terminus of mature PD-L1
for c in ch:
    seq = "".join(three2one.get(r,"X") for r in ch[c].values())
    if pdl1_sig in seq:
        print(f"*** chain {c} contains PD-L1 N-terminus signature {pdl1_sig}")
