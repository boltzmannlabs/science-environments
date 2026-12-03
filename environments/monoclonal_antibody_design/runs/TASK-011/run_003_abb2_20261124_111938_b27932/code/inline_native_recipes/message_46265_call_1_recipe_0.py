T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res=[];seen=set()
for l in open('6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H':
        r=l[17:20].strip()
        if r in T2O:
            k=l[22:27]
            if k not in seen: seen.add(k); res.append((k,r))
seq=''.join(T2O[r] for _,r in res)
print("VH len",len(seq))
# CSV native CDRs
cdr1="GFTFDDYA"; cdr2="INWSSGGI"; cdr3="ARDIGGFGEFYWNFGL"
for name,cdr in [("HCDR1",cdr1),("HCDR2",cdr2),("HCDR3",cdr3)]:
    i=seq.find(cdr)
    print(name,len(cdr),"0-based",i,"1-based",i+1,"-",i+len(cdr))
print("VH:",seq)
