three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chains={}
order=[]
with open('4ZQK.pdb') as f:
    for line in f:
        if line.startswith(('ATOM','HETATM')) and not line.startswith('HETATM'):
            ch=line[21]
            if ch not in chains: chains[ch]=[]; order.append(ch)
            rn=line[17:20].strip(); ss=line[22:26].strip()
            chains[ch].append((three2one.get(rn,'X'),int(ss)))
for ch in order:
    rs=chains[ch]
    print(ch, 'residues', rs[0][1], '-', rs[-1][1], 'len', len(rs))
    print(''.join(x[0] for x in rs))
