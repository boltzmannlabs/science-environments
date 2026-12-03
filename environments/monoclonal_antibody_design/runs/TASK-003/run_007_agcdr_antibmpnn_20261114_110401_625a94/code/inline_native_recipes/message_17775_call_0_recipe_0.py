aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq = {}
for line in open('2_model_0.pdb'):
    if line.startswith('ATOM') and line[17:20].strip() in aa3to1:
        seq[(line[21], int(line[22:26]))] = aa3to1[line[17:20].strip()]
a = ''.join(v for (c,r), v in sorted(seq.items(), key=lambda k:(k[0][0],k[0][1])) if c=='A')
print('chain A len', len(a))
print(a)
print()
print('starts PD-1?', a.startswith('NPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQI'))
print('contains H965 VH?', 'EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYAMSWVRQAPGKGLEWVSAISGGGSYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAKEYINTFTYWGQGTLVTVSS' in a)
