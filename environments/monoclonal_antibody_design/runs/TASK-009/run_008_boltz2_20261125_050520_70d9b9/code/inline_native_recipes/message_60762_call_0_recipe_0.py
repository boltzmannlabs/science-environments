import os, glob
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design"
for run in sorted(os.listdir(E)):
    d=os.path.join(E,run)
    if not os.path.isdir(d): continue
    fasta=os.path.join(d,"sequences.fasta")
    print("="*15,run)
    if os.path.exists(fasta):
        txt=open(fasta).read()
        print("  sequences.fasta bytes",len(txt),"headers:",[l[:60] for l in txt.splitlines() if l.startswith(">")][:6])
    # raw dir listing
    raw=os.path.join(d,"raw")
    if os.path.isdir(raw):
        fs=sorted(os.listdir(raw))
        print("  raw files (",len(fs),"):",fs[:15])
