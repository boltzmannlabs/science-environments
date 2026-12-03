import os
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
seqs={}
for run in sorted(os.listdir(E)):
    d=os.path.join(E,run)
    if not os.path.isdir(d): continue
    fa=os.path.join(d,"sequences.fasta")
    hid=None; chunks=[]
    for l in open(fa):
        l=l.strip()
        if l.startswith(">"):
            if hid: seqs.setdefault(hid,(run,"".join(chunks)))
            hid=l[1:].split()[0]; chunks=[]
        elif l: chunks.append(l)
    if hid: seqs.setdefault(hid,(run,"".join(chunks)))
print("unique:",len(seqs))
for hid,(run,s) in seqs.items():
    print(f"  {hid:35s} len={len(s):3d}")
