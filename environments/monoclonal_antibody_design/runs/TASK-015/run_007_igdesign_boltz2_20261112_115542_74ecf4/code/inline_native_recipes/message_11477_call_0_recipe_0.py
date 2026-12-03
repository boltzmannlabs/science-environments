from Bio import PDB
from Bio.PDB.PDBParser import PDBParser
import re

p = PDBParser(QUIET=True)
s = p.get_structure('6u6u','/home/boltzmann10/.sci/cache/scratch/6u6u.pdb')

# Standard 3-1 letter code
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def get_seq(chain_id, max_res=130):
    chain = s['A'][chain_id]
    res_list = list(chain.get_residues())
    seq = ''
    positions = []
    for r in res_list:
        resname = r.get_resname()
        if resname in aa3to1 and 'HETATM' not in r.get_level():
            seq += aa3to1[resname]
            positions.append((len(seq)-1, r.get_id()[1]))
    return seq, positions, res_list

for cid in ['H','L','R']:
    seq, positions, reslist = get_seq(cid)
    print(f"=== Chain {cid}: {len(seq)} residues ===")
    print(seq)
    print()
