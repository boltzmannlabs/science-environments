# split complex into antibody (H+L) and antigen (P) PDBs
lines = open('inputs/pd1_frk_fv_complex.pdb').read().splitlines()
antibody, antigen = [], []
for line in lines:
    if line.startswith('ATOM'):
        (antibody if line[21] in 'HL' else antigen).append(line)
with open('inputs/fv_scaffold.pdb', 'w') as f:
    f.write('\n'.join(antibody) + '\nTER\nEND\n')
with open('inputs/pd1_antigen.pdb', 'w') as f:
    f.write('\n'.join(antigen) + '\nTER\nEND\n')
print('fv_scaffold.pdb atoms:', len(antibody), '| pd1_antigen.pdb atoms:', len(antigen))
