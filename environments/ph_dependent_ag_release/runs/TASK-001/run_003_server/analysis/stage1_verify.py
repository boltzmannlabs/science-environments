
import json, re
from pathlib import Path
# Read fixed sequences
def read_seq(path):
    seqs={}
    for line in Path(path).read_text().splitlines():
        if line.startswith(">"):
            cur=line[1:].strip(); seqs[cur]=[]
        elif line.strip():
            seqs[cur].append(line.strip())
    return {k:"".join(v) for k,v in seqs.items()}
fixed=read_seq("inputs/fixed_sequences.fasta")
parent=read_seq("inputs/parent_sequences.fasta")
edits=json.loads(Path("inputs/sequence_edits.json").read_text())
print("fixed H len:", len(fixed["H"]), "L len:", len(fixed["L"]))
# Verify edits match parent->fixed
for e in edits["edits"]:
    ch=e["chain"]; pos=e["sequence_position"]-1
    assert parent[ch][pos]==e["from"], (ch,pos,parent[ch][pos],e["from"])
    assert fixed[ch][pos]==e["to"], (ch,pos,fixed[ch][pos],e["to"])
    print(f"edit verified: chain {ch} seqpos {e['sequence_position']} {e['from']}->{e['to']}")
# Map to coordinate residue numbers in PDB
pdb=Path("inputs/parent_HL.pdb").read_text()
residues={}
for line in pdb.splitlines():
    if line.startswith("ATOM") or line.startswith("HETATM"):
        chain=line[21]; resnum=int(line[22:26]); resname=line[17:20].strip()
        residues.setdefault(chain,set()).add(resnum)
for ch in ["H","L"]:
    nums=sorted(residues[ch])
    print(ch, "coordinate residues", nums[0], "-", nums[-1], "count", len(nums))
# Build 3-letter to 1-letter
THREE_TO_ONE={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# Extract coordinate sequence
coord_seq={}
last=None
for line in pdb.splitlines():
    if not (line.startswith("ATOM") or line.startswith("HETATM")): continue
    chain=line[21]; resnum=int(line[22:26]); resname=line[17:20].strip()
    if (chain,resnum)!=(last):
        coord_seq.setdefault(chain,{})[resnum]=THREE_TO_ONE.get(resname,resname[0])
        last=(chain,resnum)
# Align fixed seq to coordinate: find offset
for ch in ["H","L"]:
    cseq="".join(coord_seq[ch][k] for k in sorted(coord_seq[ch]))
    fseq=fixed[ch]
    # find where fseq starts in cseq
    idx=cseq.find(fseq[:20])
    print(ch, "coord seq len", len(cseq), "fixed len", len(fseq), "offset", idx, "coord start res", sorted(coord_seq[ch])[0]+idx)
# Save maps
out={}
for ch in ["H","L"]:
    cseq="".join(coord_seq[ch][k] for k in sorted(coord_seq[ch]))
    fseq=fixed[ch]
    idx=cseq.find(fseq[:20])
    out[ch]={"coord_residue_start":sorted(coord_seq[ch])[0]+idx, "fixed_len":len(fseq), "edits":[]}
    for e in edits["edits"]:
        if e["chain"]!=ch: continue
        coord_res=sorted(coord_seq[ch])[0]+idx+e["sequence_position"]-1
        out[ch]["edits"].append({"seq_pos":e["sequence_position"], "coord_res":coord_res, "from":e["from"], "to":e["to"]})
Path("analysis/residue_map.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
