import math
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res={}; ca={}
for line in open('5ggs.pdb'):
    if line.startswith('ATOM') and line[13:15]=='CA':
        ch,resn,resi = line[21], line[17:20].strip(), int(line[22:26])
        if resn in aa3to1:
            res[(ch,resi)]=resn; ca[(ch,resi)]=(float(line[30:38]),float(line[38:46]),float(line[46:54]))
for ch in ['A','B','C','D','Y']:
    ks = sorted(i for (c,i) in res if c==ch)
    if not ks: print(ch,'EMPTY'); continue
    seq=''.join(aa3to1[res[(ch,i)]] for i in ks)
    print(f'chain {ch}: {ks[0]}-{ks[-1]} len={len(seq)}')
    print(seq)
# PD-1 Y vs UniProt Q15116
uni = 'MQIPQAPWPVVWAVLQLGWRPGWFLDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAEVPTAHPSPSPRPAGQFQTLVVGVVGGLLGSLVLLVWVLAVICSRAARGTIGARRTGQPLKEDPSAVPVFSVDYGELDFQWREKTPEPPVPCVPEQTEYATIVFPSGMGTSSPARRGSADGPRSAQPLRPEDGHCSWPL'
ks = sorted(i for (c,i) in res if c=='Y')
diff=[(i, uni[i-1], aa3to1[res[('Y',i)]]) for i in ks if uni[i-1]!=aa3to1[res[('Y',i)]]]
print('5GGS PD-1 vs UniProt diffs:', diff)
miss=[i for i in range(ks[0],ks[-1]+1) if ('Y',i) not in res]
print('missing in density:', miss)
# pembrolizumab epitope on PD-1 (CA<10A to VH/VL)
epi=[]
for (c,i),p in ca.items():
    if c!='Y': continue
    if min(math.dist(p,q) for (c2,j),q in ca.items() if c2 in 'ABCD') < 10.0:
        epi.append(i)
print('PD-1 residues within 10A CA of Fab:', epi)
