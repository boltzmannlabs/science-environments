import re
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res = {}  # (ch,resi) -> resn
ca = {}
for line in open('4zqk.pdb'):
    if line.startswith('ATOM') and line[13:15]=='CA':
        ch, resn, resi = line[21], line[17:20].strip(), int(line[22:26])
        if resn in aa3to1:
            res[(ch,resi)] = resn; ca[(ch,resi)] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
# numbering gaps in chain B (PD-1)
bs = sorted(i for (c,i) in res if c=='B')
gaps = [(bs[k], bs[k+1]) for k in range(len(bs)-1) if bs[k+1] != bs[k]+1]
print('PD-1 chain B range', bs[0], bs[-1], 'gaps:', gaps)
# UniProt Q15116 for comparison
uni = ''.join('MQIPQAPWPVVWAVLQLGWRPGWFLDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAEVPTAHPSPSPRPAGQFQTLVVGVVGGLLGSLVLLVWVLAVICSRAARGTIGARRTGQPLKEDPSAVPVFSVDYGELDFQWREKTPEPPVPCVPEQTEYATIVFPSGMGTSSPARRGSADGPRSAQPLRPEDGHCSWPL'.split())
pd1obs = ''.join(res[( 'B',i)] and aa3to1[res[('B',i)]] for i in bs)
pd1uni = ''.join(uni[i-1] for i in bs if True)
# for gapped numbering, build aligned strings
s_obs, s_uni = [], []
for i in bs:
    s_obs.append(aa3to1[res[('B',i)]]); s_uni.append(uni[i-1])
diffs = [(bs[k], s_uni[k], s_obs[k]) for k in range(len(bs)) if s_uni[k] != s_obs[k]]
print('mismatch vs UniProt at same index:', diffs)
missing = [i for i in range(bs[0], bs[-1]+1) if ('B',i) not in res]
print('PD-1 residues absent from density:', missing, '-> UniProt:', ''.join(uni[i-1] for i in missing))
# interface: PD-L1 (A) residues vs PD-1 (B) CA within 12A then min heavy-atom contact... simple CA<10A proxy list
import math
def d(p,q): return math.dist(p,q)
iface = []
for (c,i),p in ca.items():
    if c!='B': continue
    best = min(d(p,q) for (c2,j),q in ca.items() if c2=='A')
    if best < 10.0: iface.append((i, aa3to1[res[('B',i)]], round(best,1)))
print('PD-1 residues with CA within 10A of PD-L1 CA:', len(iface))
print(sorted(iface))
