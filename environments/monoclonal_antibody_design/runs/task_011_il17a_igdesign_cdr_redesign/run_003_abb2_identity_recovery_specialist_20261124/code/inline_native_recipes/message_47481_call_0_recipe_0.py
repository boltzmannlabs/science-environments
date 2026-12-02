T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
O2T={v:k for k,v in T2O.items()}
vh="EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS"
vl="EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRATGIPARFSGSGSGTDFTLTISSLEPEDFAVYYCQQRSNWPPATFGGGTKVEIK"
assert vh.endswith("TVTVSS") and vl.endswith("GTKVEIK"), (vh[-6:],vl[-7:])
H_DOM, L_DOM = 123, 108
# CDR sanity on full VH
assert vh[25:33]=="GFTFDDYA" and vh[50:58]=="INWSSGGI" and vh[96:112]=="ARDIGGFGEFYWNFGL"

chains={}
for l in open('6ppg.pdb'):
    if l.startswith('ATOM'):
        ch=l[21]
        if ch in 'HLF':
            key=l[22:27]
            chains.setdefault(ch,{}).setdefault(key,[]).append(l.rstrip('\n'))
hkeys=list(chains['H'].keys()); lkeys=list(chains['L'].keys())
# sanity: extracted PDB H[:123] sequence equals CSV VH
def seqof(keys,ch):
    s=''
    for k in keys:
        rn=chains[ch][k][0][17:20].strip()
        s+=T2O.get(rn,'X')
    return s
assert seqof(hkeys,'H')[:H_DOM]==vh, "VH mismatch"
assert seqof(lkeys,'L')[:L_DOM]==vl, "VL mismatch"
fkeys=list(chains['F'].keys())
fseq=seqof(fkeys,'F')

out=open('complex_hlf_6ppg.pdb','w')
def write_seqres(ch,seq):
    lines=[]
    for i in range(0,len(seq),13):
        chunk=seq[i:i+13]
        lines.append(f"SEQRES {i//13+1:3d} {ch} {len(seq):4d}  "+" ".join(O2T[a] for a in chunk))
    return lines
for ch,seq in (('H',vh),('L',vl),('F',fseq)):
    for l in write_seqres(ch,seq): out.write(l+"\n")
keep={'H':set(hkeys[:H_DOM]),'L':set(lkeys[:L_DOM]),'F':set(fkeys)}
atom_count=0
for ch in 'HLF':
    for k in (hkeys[:H_DOM] if ch=='H' else lkeys[:L_DOM] if ch=='L' else fkeys):
        for l in chains[ch][k]:
            out.write(l+"\n"); atom_count+=1
    out.write("TER\n")
out.write("END\n"); out.close()
print("atoms:",atom_count,"| chains H",H_DOM,"L",L_DOM,"F",len(fkeys))
import hashlib
print(hashlib.sha256(open('complex_hlf_6ppg.pdb','rb').read()).hexdigest())
