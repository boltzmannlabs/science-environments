T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def chainseq(p,ch):
    res=[]
    seen=set()
    for l in open(p):
        if l.startswith('ATOM') and l[21]==ch:
            r=l[17:20].strip()
            if r in T2O:
                k=l[22:27]
                if k not in seen:
                    seen.add(k); res.append((k,r))
    return res
for ch in 'HLFABG':
    res=chainseq('6ppg.pdb',ch)
    seq=''.join(T2O[r] for _,r in res)
    print(ch,len(res),' '.join(f"{k.strip()}" for k,_ in res[:3]),'...',seq[:40])
