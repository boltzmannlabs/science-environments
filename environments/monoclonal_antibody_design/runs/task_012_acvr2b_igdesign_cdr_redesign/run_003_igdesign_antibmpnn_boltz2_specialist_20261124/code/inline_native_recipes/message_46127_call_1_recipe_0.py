# Derive CDR positions in 5NGV chain H (VH) for IgDesign masks + record identity evidence
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res={} ; order=[]
for line in open('inputs/5ngv.pdb'):
    if line.startswith('ATOM') and line[21]=='H':
        resn=line[17:20].strip()
        if resn not in T2O: continue
        key=line[22:27]
        if key not in res:
            res[key]=T2O[resn]; order.append(key)
order.sort(key=lambda k:(int(k[0:4]),k[4]))
vh=''.join(res[k] for k in order)
print("5NGV H (as-ordered, resnum-keyed) len",len(vh))
# CDRs from released CSV
hcdr1,hcdr2,hcdr3="GYTFTSSY","INPVSGST","ARGGWFDY"
i1=vh.find(hcdr1); i2=vh.find(hcdr2); i3=vh.find(hcdr3)
print("0-based indices: HCDR1",i1,"-",i1+len(hcdr1)-1,"| HCDR2",i2,"-",i2+len(hcdr2)-1,"| HCDR3",i3,"-",i3+len(hcdr3)-1)
print("flank HCDR1:",vh[max(0,i1-6):i1],"[",hcdr1,"]",vh[i1+8:i1+14])
print("flank HCDR2:",vh[max(0,i2-6):i2],"[",hcdr2,"]",vh[i2+8:i2+14])
print("flank HCDR3:",vh[max(0,i3-6):i3],"[",hcdr3,"]",vh[i3+8:i3+14])
print("unique?",vh.count(hcdr1),vh.count(hcdr2),vh.count(hcdr3))
# also VL check for CSV native? light chain not edited but record pairing
