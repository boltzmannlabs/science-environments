import os

fp = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/inputs/7ri1.pdb"
seqs = {}
order = []
for ln in open(fp):
    if ln.startswith("SEQRES"):
        parts = ln.split()
        ch = parts[2]
        if ch not in seqs:
            seqs[ch] = []
            order.append(ch)
        seqs[ch].extend(parts[4:])
aa3to1 = {
 'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I',
 'LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
for ch in order:
    s = "".join(aa3to1.get(x, "X") for x in seqs[ch])
    print(ch, len(s), s)
