T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chains={}
for line in open('inputs/5ngv.pdb'):
    if line.startswith(('ATOM','HETATM')):
        resn=line[17:20].strip()
        if resn not in T2O: continue
        ch=line[21]; key=line[22:27]
        chains.setdefault(ch,{}).setdefault(key,resn)
for ch in sorted(chains):
    seq=''.join(T2O[ch[k]] for k in chains[ch])
    het=sum(1 for l in open('inputs/5ngv.pdb') if l.startswith('HETATM') and l[21]==ch)
    print(ch,len(seq),seq, f"hetatm={het}")
