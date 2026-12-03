# Rebuild staged PDB with SEQRES (H, L, B) from original 5i5k + ATOM records of the HLB extract
src = open('5i5k.pdb').readlines()
seqres = [l for l in src if l.startswith('SEQRES') and l[11] in 'HLB']
atoms = [l for l in open('stage/5i5k_HLB.pdb') if l.startswith('ATOM')]
with open('stage/5i5k_HLB_seqres.pdb','w') as f:
    f.writelines(seqres)
    f.writelines(atoms)
    f.write('TER\nEND\n')
# sanity: SEQRES sequence vs ATOM sequence per chain
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
from collections import OrderedDict
for ch in 'HLB':
    sr = ''
    for l in seqres:
        if l[11] == ch:
            for r in l[19:].split():
                sr += three2one.get(r,'x')
    at = OrderedDict()
    for l in atoms:
        if l[21] == ch and l[17:20].strip() in three2one:
            at[l[22:27].strip()] = three2one[l[17:20].strip()]
    atseq = ''.join(at.values())
    print(f"chain {ch}: SEQRES {len(sr)} aa, ATOM {len(atseq)} aa, atom-seq contained in seqres: {atseq in sr}")
import hashlib
print('sha256:', hashlib.sha256(open('stage/5i5k_HLB_seqres.pdb','rb').read()).hexdigest())
