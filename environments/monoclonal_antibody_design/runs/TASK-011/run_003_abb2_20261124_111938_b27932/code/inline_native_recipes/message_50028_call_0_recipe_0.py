# Even single-chain fits are 9-12 A?! That means the structures genuinely differ or numbering differs.
# Critical check: is the 6PPG H chain SEQUENCE order actually sequential 1..226 with no gaps in DENSITY?
# Some residues may be disordered (missing from ATOM) -> my "sorted keys[:123]" skipped numbers.
seen=[]
s=set()
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H':
        rn=l[22:27].strip()
        if rn not in s: s.add(rn); seen.append(int(rn))
gaps=[(a,b) for a,b in zip(seen,seen[1:]) if b!=a+1]
print("H gaps:", gaps[:20])
print("H count:", len(seen), "min/max:", min(seen), max(seen))
seen2=[]; s2=set()
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='L':
        rn=l[22:27].strip()
        if rn not in s2: s2.add(rn); seen2.append(int(rn))
gaps2=[(a,b) for a,b in zip(seen2,seen2[1:]) if b!=a+1]
print("L gaps:", gaps2[:20], "count:", len(seen2), "max:", max(seen2))
