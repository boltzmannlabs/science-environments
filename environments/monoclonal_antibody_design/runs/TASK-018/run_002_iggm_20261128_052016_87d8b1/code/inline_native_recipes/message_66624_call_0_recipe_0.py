from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
import pathlib, json, hashlib
pdb='/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb'
s=PDBParser(QUIET=True).get_structure('8tbq',pdb)[0]
seqs={}
for cid in ['H','L','P']:
    rs=[r for r in s[cid] if r.get_resname() in {
      'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'}]
    seqs[cid]=''.join(seq1(r.get_resname()) for r in rs)
    print(cid,len(seqs[cid]),seqs[cid])
print('H masked:', ''.join('X' if (i+1) in set(list(range(25,31))+list(range(46,59))+list(range(96,113))) else a for i,a in enumerate(seqs['H'])))
