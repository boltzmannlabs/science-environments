import csv, hashlib, os
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
for name in ("run_files.csv",):
    p=os.path.join(R1s,"inputs","execution_records",name)
    rows=list(csv.reader(open(p)))
    tgt=f"src/{T}/run_001_antibmpnn_fixed_backbone/logs/agent_scientist_log.md"
    for r in rows[1:]:
        if r[0]==tgt: r[1],r[2]=h(os.path.join(N,tgt)),str(os.path.getsize(os.path.join(N,tgt)))
    with open(p,"w",newline="") as f: csv.writer(f).writerows(rows)
p2=os.path.join(R1s,"inputs","saved_artifacts.csv")
rows=list(csv.reader(open(p2)))
for r in rows[1:]:
    if r[0]==tgt: r[1],r[2]=h(os.path.join(N,tgt)),str(os.path.getsize(os.path.join(N,tgt)))
with open(p2,"w",newline="") as f: csv.writer(f).writerows(rows)
# cascade: run_files.csv/saved_artifacts.csv hashes changed -> refresh their own rows in run_files.csv, then run.yaml
for p in (os.path.join(R1s,"inputs","execution_records","run_files.csv"), os.path.join(R1s,"inputs","saved_artifacts.csv")):
    rel=os.path.relpath(p,N)
    rp=os.path.join(R1s,"inputs","execution_records","run_files.csv")
    rows=list(csv.reader(open(rp)))
    for r in rows[1:]:
        if r[0]==rel: r[1],r[2]=h(p),str(os.path.getsize(p))
    with open(rp,"w",newline="") as f: csv.writer(f).writerows(rows)
    # and saved_artifacts row for run_files.csv
    rows=list(csv.reader(open(p2)))
    for r in rows[1:]:
        if r[0]==rel: r[1],r[2]=h(p),str(os.path.getsize(p))
    with open(p2,"w",newline="") as f: csv.writer(f).writerows(rows)
print("cascade refreshed")
