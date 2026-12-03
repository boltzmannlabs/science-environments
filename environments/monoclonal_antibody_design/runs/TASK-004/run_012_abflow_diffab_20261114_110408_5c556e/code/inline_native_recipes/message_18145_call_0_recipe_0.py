# Identify DiffAb's H3 residues on chain C (seq idx 95-113) and their numbering
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res = []
for line in open('gen_diffab_n32/5bv7_diffab_000.pdb'):
    if line.startswith('ATOM') and line[21]=='C' and line[12:16].strip()=='CA':
        res.append((line[22:27], three2one.get(line[17:20].strip(),'X')))
h3 = res[95:114]
print('H3 residues (key, aa):', h3[:5], '...', h3[-3:])
print('H3 seq:', ''.join(a for _,a in h3))
