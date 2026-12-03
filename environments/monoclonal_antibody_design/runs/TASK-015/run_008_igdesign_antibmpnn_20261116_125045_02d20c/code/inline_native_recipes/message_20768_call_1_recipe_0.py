import sys
sys.path.insert(0, '/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src')
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
p = PDBParser(QUIET=True)
s = p.get_structure('x', '/home/boltzmann10/.sci/cache/scratch/task015_prep/6u6u.pdb')
for ch in s[0]:
    residues = [r for r in ch.get_residues() if r.id[0] == ' ']
    seq = ''.join(seq1(r.get_resname()) for r in residues)
    print(ch.id, len(residues), seq[:60])
