from Bio import PDB
from Bio.PDB.PDBParser import PDBParser

p = PDBParser(QUIET=True)
s = p.get_structure('6u6u','/home/boltzmann10/.sci/cache/scratch/6u6u.pdb')
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

model = s[0]
for cid in ['H','L','R']:
    chain = model[cid]
    res_list = list(chain.get_residues())
    seq = ''
    for r in res_list:
        rn = r.get_resname()
        if rn in aa3to1:
            seq += aa3to1[rn]
    print(f"=== Chain {cid}: {len(seq)} residues ===")
    print(seq)
    print()

# Verify HCDR positions in heavy chain
hseq = None
for cid in ['H']:
    chain = model[cid]
    seq = ''
    for r in chain.get_residues():
        rn = r.get_resname()
        if rn in aa3to1: seq += aa3to1[rn]
    hseq = seq
for name, cdr in [('HCDR1','GYSFTSSW'),('HCDR2','INPGNVRT'),('HCDR3','TVVFYGEPYFPY')]:
    idx = hseq.find(cdr)
    print(f"{name} {cdr}: 0-indexed positions {idx}..{idx+len(cdr)-1} -> {list(range(idx, idx+len(cdr)))}")
