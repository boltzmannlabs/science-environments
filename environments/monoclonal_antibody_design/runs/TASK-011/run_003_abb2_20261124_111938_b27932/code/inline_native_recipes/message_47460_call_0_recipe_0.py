# Write complex_HLF.pdb: chains H (VH 1-120 only), L (VL 1-108 only), F (IL-17F full 109 res)
# Family precedent (task_015): Fv-only + antigen; VH 119/VL 108 kept where possible.
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
O2T={v:k for k,v in T2O.items()}
vh="EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS"
vl="EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRATGIPARFSGSGSGTDFTLTISSLEPEDFAVYYCQQRSNWPPATFGGGTKVEIK"
# VH domain ends at ...TVTVSS = 120 residues (variable); CH1 starts ASTKGPS...
# Find boundary: TVTVSS ends at position?
i=vh.find("TVTVSS")
print("VH variable domain length:", i+6)  # ends at 120
j=vl.find("GTKVEIK")
print("VL variable domain length:", j+7)

chains={}
order=[]
for l in open('6ppg.pdb'):
    if l.startswith('ATOM'):
        ch=l[21]
        if ch in 'HLF':
            key=(ch,l[22:27])
            if ch not in chains: chains[ch]={}; order.append(ch)
            chains[ch].setdefault(key,[]).append(l.rstrip('\n'))

out=open('complex_hlf_6ppg.pdb','w')
# SEQRES + ATOM for H (first 120 residues), L (first 107), F (all)
seqres_seqs={'H':vh[:120],'L':vl[:107]}
# H chain residue keys in order
hkeys=list(chains['H'].keys()); lkeys=list(chains['L'].keys())
print("H residues in pdb:",len(hkeys),"L:",len(lkeys))
def write_seqres(f,ch,seq):
    f.write(f"SEQRES   1 {ch} {len(seq):4d}  ")
    for i,aa in enumerate(seq,1):
        f.write(O2T[aa]+" ")
        if i%13==0 and i<len(seq): f.write(f"\nSEQRES {i//13+1:3d} {ch} {len(seq):4d}  ")
    f.write("\n")
write_seqres(out,'H',vh[:120])
write_seqres(out,'L',vl[:107])
# F seq
fseq=[]
seen=[]
for k in chains['F']:
    rn=[v[0][17:20].strip() for v in [chains['F'][k]]][0]
    fseq.append(T2O.get(rn,'X'))
fseq=''.join(fseq)
write_seqres(out,'F',fseq)
keep={'H':set(hkeys[:120]),'L':set(lkeys[:107]),'F':set(chains['F'].keys())}
for ch in 'HLF':
    for k in chains[ch]:
        if k in keep[ch]:
            for l in chains[ch][k]:
                if l.startswith('ATOM') and l[76:78].strip()=='' or True:
                    out.write(l+"\n")
    # TER after each chain
    last=chains[ch][[k for k in chains[ch] if k in keep[ch]][-1]]
    out.write("TER\n")
out.write("END\n")
out.close()
import subprocess
print(subprocess.run(['grep','-c','^ATOM','complex_hlf_6ppg.pdb'],capture_output=True,text=True).stdout)
print("F seq len:",len(fseq))
