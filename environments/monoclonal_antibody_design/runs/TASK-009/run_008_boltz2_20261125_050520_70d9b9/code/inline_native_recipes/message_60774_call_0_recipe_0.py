import os, json, csv, glob
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
T="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
# collect candidate sequences with identifiers from 4 runs; verify uniqueness and length
seqs={}
for run in sorted(os.listdir(E)):
    d=os.path.join(E,run)
    if not os.path.isdir(d): continue
    fa=os.path.join(d,"sequences.fasta")
    for l in open(fa):
        l=l.strip()
        if l.startswith(">"):
            hid=l[1:].split()[0]
        elif l and set(l)<=set("ACDEFGHIKLMNPQRSTVWY"):
            seqs.setdefault(hid,(run,l))
print("total unique sequence records:",len(seqs))
for hid,(run,s) in list(seqs.items()):
    print(f"  {hid:40s} len={len(s):3d} run={run[:14]}")
