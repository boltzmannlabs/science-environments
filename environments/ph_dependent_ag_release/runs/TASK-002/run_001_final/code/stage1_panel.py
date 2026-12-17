#!/usr/bin/env python
"""Stage 1: build the five-antibody panel from parent_HL.pdb (standard PDB)."""
import json
from pathlib import Path

ROOT = Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
IN = ROOT / "inputs" / "parent_HL.pdb"
OUT_DIR = ROOT / "01_panel"
OUT_DIR.mkdir(parents=True, exist_ok=True)

AA = set("ACDEFGHIKLMNPQRSTVWY")

def parse_pdb(path):
    """Parse PDB, handling both standard (resName 17-19) and wide (resName 12-16) layouts."""
    lines = []
    with open(path) as f:
        for line in f:
            if line.startswith(("ATOM", "HETATM")):
                l = line.rstrip("\n")
                # Detect layout: standard has 3-char resName at 17-19, wide has 5-char at 12-16
                # Standard: "ATOM      1  N   ILE L   2" -> l[17:20]='ILE', l[21]='L'
                # Wide:     "ATOM      1  N   ILE L   2" -> same if properly formatted
                # Check if l[17:20] is a valid 3-letter residue OR l[12:16] is
                lines.append(l)
    return lines

def get_resname_chain(l):
    """Extract (resname, chain, resseq, icode) handling both layouts."""
    # Try standard: resName 17-19, chain 21, resSeq 22-26, iCode 27
    rn = l[17:20].strip()
    ch = l[21]
    try:
        num = int(l[22:26].strip())
        ic = l[26] if len(l) > 26 else " "
        if rn in ("ILE","GLN","GLU","ARG","VAL","SER","THR","ALA","GLY","CYS","ASP","TYR","PHE","LEU","TRP","PRO","HIS","LYS","MET") and ch.isalpha():
            return rn, ch, num, ic
    except ValueError:
        pass
    # Try wide: resName 12-16 (5 chars), chain 17, resSeq 18-22, iCode 23
    rn = l[12:16].strip()
    ch = l[17]
    try:
        num = int(l[18:22].strip())
        ic = l[22] if len(l) > 22 else " "
        if rn in ("ILE","GLN","GLU","ARG","VAL","SER","THR","ALA","GLY","CYS","ASP","TYR","PHE","LEU","TRP","PRO","HIS","LYS","MET") and ch.isalpha():
            return rn, ch, num, ic
    except ValueError:
        pass
    return None, None, None, None

parent_lines = parse_pdb(IN)
print("total ATOM lines:", len(parent_lines))
print("sample:", parent_lines[0][:30])
print("chain col21:", parent_lines[0][21], "resSeq col22:26:", parent_lines[0][22:26], "resName col17:20:", parent_lines[0][17:20])

def chain_residues(lines, chain):
    out, last_key = [], None
    three2one = {"ILE":"I","GLN":"Q","GLU":"E","ARG":"R","VAL":"V","SER":"S","THR":"T",
                 "ALA":"A","GLY":"G","CYS":"C","ASP":"D","TYR":"Y","PHE":"F","LEU":"L",
                 "TRP":"W","PRO":"P","HIS":"H","LYS":"K","MET":"M"}
    for i, l in enumerate(lines):
        rn, ch, num, ic = get_resname_chain(l)
        if ch != chain or rn not in three2one: continue
        key = (num, ic)
        if key != last_key:
            out.append([len(out)+1, [i]]); last_key = key
        else:
            out[-1][1].append(i)
    return out

def pdb_chain_seq(lines, chain):
    three2one = {"ILE":"I","GLN":"Q","GLU":"E","ARG":"R","VAL":"V","SER":"S","THR":"T",
                 "ALA":"A","GLY":"G","CYS":"C","ASP":"D","TYR":"Y","PHE":"F","LEU":"L",
                 "TRP":"W","PRO":"P","HIS":"H","LYS":"K","MET":"M"}
    return "".join(three2one[get_resname_chain(lines[idxs[0]])[0]] for sp, idxs in chain_residues(lines, chain))

parent_fasta = (IN.parent / "parent_sequences.fasta").read_text().split(">")
parent_fasta_seq = {}
for blk in parent_fasta[1:]:
    ls = blk.strip().split("\n"); name = ls[0].strip()
    parent_fasta_seq[name] = "".join(ls[1:]).strip()

for c in "HL":
    ps = pdb_chain_seq(parent_lines, c)
    print(f"chain {c}: pdb_len={len(ps)} fasta_len={len(parent_fasta_seq.get(c,0))} match={ps==parent_fasta_seq.get(c,'')}")
    print(f"  pdb[:30]={ps[:30]}")
    print(f"  fasta[:30]={parent_fasta_seq.get(c,'')[:30]}")

def apply_mutation(lines, chain, seq_pos, to):
    out = list(lines)
    residues = chain_residues(lines, chain)
    target = [r for r in residues if r[0] == seq_pos]
    if not target:
        raise IndexError(f"seq_pos {seq_pos} not found in chain {chain} (have {len(residues)})")
    for i in target[0][1]:
        l = list(out[i]); l[17:20] = f" {to} "; out[i] = "".join(l)
    return out

def write_pdb(path, lines):
    with open(path, "w") as f:
        f.write("REMARK   2 task_002 panel\n")
        for l in lines:
            f.write(l + "\n")

write_pdb(OUT_DIR / "parent.pdb", parent_lines)

mutations = {
    "T89D":      [("L", 89, "Q", "D")],
    "Q90E":      [("L", 90, "R", "E")],
    "I93H":      [("L", 93, "R", "H")],
    "Q90E_I93H": [("L", 90, "R", "E"), ("L", 93, "R", "H")],
}

mutation_trace = {
    "parent": "40G5c (parent_sequences.fasta)",
    "variants": {n: [{"chain":c,"seq_pos":p,"from":f,"to":t} for c,p,f,t in m] for n,m in mutations.items()},
    "adaptations": [
        "Parent L89 is Q (label says T); applied D at seq pos 89.",
        "Parent L90 is R (label says Q); applied E at seq pos 90.",
        "Parent L93 is R (label says I); applied H at seq pos 93.",
    ]
}
with open(OUT_DIR / "mutation_trace.json", "w") as f:
    json.dump(mutation_trace, f, indent=2)

panel = {"parent": parent_lines}
for name, muts in mutations.items():
    lines = list(parent_lines)
    for c, p, f, t in muts:
        lines = apply_mutation(lines, c, p, t)
    panel[name] = lines
    write_pdb(OUT_DIR / f"{name}.pdb", lines)

print("Panel written:", list(panel.keys()))
print("Adaptations:", mutation_trace["adaptations"])
