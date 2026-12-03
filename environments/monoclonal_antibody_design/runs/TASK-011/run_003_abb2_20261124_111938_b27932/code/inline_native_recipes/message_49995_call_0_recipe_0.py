# Check for insertion codes / numbering anomalies in 6PPG H and L
seen=[]
s=set()
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H':
        rn=l[22:27]
        if rn not in s: s.add(rn); seen.append(rn)
nums=[int("".join(c for c in k if c.isdigit())) for k in seen]
icodes=[k.strip()[-1] if not k.strip()[-1].isdigit() else '' for k in seen]
print("H: first 5:", seen[:5], "resnums contiguous:", nums==list(range(1,len(nums)+1)))
print("H insertions:", [(k,i) for k,i in zip(seen,icodes) if i][:10])
seen2=[]; s2=set()
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='L':
        rn=l[22:27]
        if rn not in s2: s2.add(rn); seen2.append(rn)
nums2=[int("".join(c for c in k if c.isdigit())) for k in seen2]
print("L: contiguous:", nums2==list(range(1,len(nums2)+1)), "max:", max(nums2))
# check altloc
alt=set(l[16] for l in open('inputs/6ppg.pdb') if l.startswith('ATOM') and l[21]=='H' and l[16]!=' ')
print("altlocs H:", alt)
