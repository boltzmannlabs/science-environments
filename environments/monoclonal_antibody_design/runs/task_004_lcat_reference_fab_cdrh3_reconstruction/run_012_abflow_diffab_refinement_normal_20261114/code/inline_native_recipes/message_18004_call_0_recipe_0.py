# Sequential renumbering of the masked complex (same atoms; removes IMGT gaps that
# AntiBMPNN's sequence builder reads as '-' unknown residues)
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
from collections import OrderedDict
chains = OrderedDict()
out_lines = []
# collect residues per chain in file order
for line in open('antibmpnn_input_5bv7_h3gly.pdb'):
    if line.startswith(('ATOM','TER')):
        if line.startswith('ATOM'):
            ch = line[21]
            key = (ch, line[22:27])
            chains.setdefault(ch, OrderedDict()).setdefault(key, line[17:20].strip())
# build mapping
remap = {}
for ch, resn_map in chains.items():
    for i, key in enumerate(resn_map.keys(), 1):
        remap[(ch, key)] = i
# rewrite
n = 0
for line in open('antibmpnn_input_5bv7_h3gly.pdb'):
    if line.startswith('ATOM'):
        ch = line[21]; key = (ch, line[22:27])
        newnum = remap[(ch,key)]
        icode = ' '
        line = line[:22] + f'{newnum:4d}' + icode + line[27:]
        out_lines.append(line); n += 1
    elif line.startswith('TER'):
        out_lines.append(line)
open('antibmpnn_input_5bv7_seq.pdb','w').write('\n'.join(out_lines) + '\nTER\nEND\n')
# verify chain lengths + H3 region reads GLY at 96-114
from collections import Counter
cc = Counter(); h3 = []
for line in out_lines:
    if line.startswith('ATOM'):
        ch = line[21]; num = int(line[22:26])
        cc[ch] = max(cc[ch], num)
        if ch=='C' and 96 <= num <= 114 and line[12:16].strip()=='CA':
            h3.append(line[17:20].strip())
print('chain max numbers:', dict(cc))
print('H3 96-114 residues:', ''.join('G' if r=='GLY' else 'X' for r in h3), f'({len(h3)} residues, expect 19 G)')
