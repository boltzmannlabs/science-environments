three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/agcdr_sample7_design_input.pdb"
seqs = {}
for ln in open(p):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        seqs.setdefault(ln[21], "")
        seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
h, l = seqs["H"], seqs["L"]
print("H len", len(h))
print("H 24-35 :", h[23:35], " (CDRH1 GFTFSYYY expected at 28-35)")
print("H 51-62 :", h[50:62], " (CDRH2 expected at 53-60)")
print("H 97-114:", h[96:114], " (CDRH3 expected at 99-112)")
print("L 25-34 :", l[24:34], " (CDRL1 per mask 27-32)")
print()
print("what my WRONG mask 26-33 targeted:", h[25:33], "(includes framework SG at 26-27)")
