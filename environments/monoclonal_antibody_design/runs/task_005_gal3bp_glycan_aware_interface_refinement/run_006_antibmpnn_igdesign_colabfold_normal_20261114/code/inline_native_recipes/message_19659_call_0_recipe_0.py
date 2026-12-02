# Step through get_seqres_seq body manually with pdb
from igdesign.data.pdb_parser import PDBParserAnnotator
import pandas as pd, numpy as np
p=PDBParserAnnotator()
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
chain="A"
seqres_entries=[]
with open(f,"rb") as fh:
    lines=fh.readlines()
print("n lines:", len(lines))
for raw in lines:
    line=raw.decode("utf-8","ignore").rstrip()
    if line[:6]!="SEQRES": continue
    if line[11]!=chain: continue
    seqres_entries.append((int(line[6:10]), line[19:].split()))
print("entries:", len(seqres_entries))
# now the loop
seqres_entries=sorted(seqres_entries,key=lambda x:x[0])
residues_chain=[]
for i,(idx,residues) in enumerate(seqres_entries):
    residues_chain+=residues
    if i==0:
        assert idx==1
        idx_prev=idx; residues_prev=residues; continue
    assert idx==idx_prev+1
    idx_prev=idx
    if i==len(seqres_entries)-1: continue
    assert len(residues)==len(residues_prev)
    residues_prev=residues
print("residues_chain:", len(residues_chain))
from igdesign.data.pdb_parser import three2one
s="".join([three2one(x) for x in residues_chain])
print("final:", len(s), s[:30])
