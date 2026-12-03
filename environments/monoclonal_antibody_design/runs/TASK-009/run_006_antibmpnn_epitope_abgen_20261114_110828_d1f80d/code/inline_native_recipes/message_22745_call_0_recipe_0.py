three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/agcdr_sample7_design_input.pdb"
seqs = {}
for ln in open(p):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        seqs.setdefault(ln[21], "")
        seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
h, l = seqs["H"], seqs["L"]
CDRS = {("H","CDRH1"): (28,35,"GFTFSYYY"), ("H","CDRH2"): (53,60,"ISPSSGYT"), ("H","CDRH3"): (99,112,"ARYYYGYYYSHMDY"),
        ("L","CDRL1"): (27,32,"QSISSY"), ("L","CDRL2"): (50,52,"AAS"), ("L","CDRL3"): (89,97,"QQSRSGLHT")}
print("Mask mapping evidence vs uploaded agcdr_sample7_design_input.pdb (sha256 ede179e0...)")
for (ch,name),(a,b,ref) in CDRS.items():
    s = h if ch=="H" else l
    got = s[a-1:b]
    print(f"{name} {ch}{a}-{b}: {got} {'MATCH' if got==ref else 'MISMATCH'}")
print("wrong mask 26-33 on 123-aa H selected:", h[25:33], "(framework contamination)")
print("H fixed: 1-27,36-52,61-98,113-123; L fixed: 1-26,33-49,53-88,98-107; antigen chain A not designed")
