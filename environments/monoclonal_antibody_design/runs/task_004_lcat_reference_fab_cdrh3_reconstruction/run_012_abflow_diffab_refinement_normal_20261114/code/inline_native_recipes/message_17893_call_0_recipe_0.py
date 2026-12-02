# find H3 residues in the IMGT pdb by matching native H3 seq in chain C
import json
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res = {}
for line in open('/home/boltzmann10/lcat_task004/AbFlow/datasets/pdb/5bv7.pdb'):
    if line.startswith('ATOM') and line[21]=='C':
        num = line[22:27]; res[num] = three2one.get(line[17:20].strip(),'X')
keys = sorted(res.keys(), key=lambda k:(int(''.join(c for c in k if c.isdigit())), k))
seq = ''.join(res[k] for k in keys)
native_h3 = 'AREGAAVRSFYYSYYGMDV'
i = seq.find(native_h3)
print('chain C length:', len(seq), '| H3 at seq idx', i, '-', i+18)
print('H3 residue numbers:', [keys[j] for j in range(i, i+19)])
print('flanking:', keys[i-1], keys[i], keys[i+18], keys[i+19] if i+19<len(keys) else 'END')
