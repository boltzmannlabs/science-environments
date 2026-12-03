import json, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# FXI chain C from SEQRES
fxi = []
for line in open(f"{ROOT}/inputs/6hhc_seqres.pdb"):
    if line.startswith('SEQRES') and line[11] == 'C':
        fxi.extend(line[19:].split())
fxi_seq = ''.join(three[r] for r in fxi)
print(f"FXI chain C: {len(fxi_seq)} aa")
print(fxi_seq[:80])

# designed sequences: reference + 10 candidates
seqs = {}
key = None
for line in open(f"{ROOT}/fxi_results/designed_sequences.fasta"):
    line = line.strip()
    if line.startswith('>'):
        key = line[1:]
        seqs[key] = ''
    elif line:
        seqs[key] += line
for k, v in seqs.items():
    print(f"{k}: H={len(v)}")
print("total records:", len(seqs))

# The 10 candidates (5 hcdr3 + 5 hcdr123) + reference; find names
names = sorted(seqs.keys())
print(json.dumps(names, indent=0))