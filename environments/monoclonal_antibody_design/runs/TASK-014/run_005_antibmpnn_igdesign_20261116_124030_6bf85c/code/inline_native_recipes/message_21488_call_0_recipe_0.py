import json, hashlib, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
ok=True
for run in ("run_001_antibmpnn_fixed_backbone","run_002_igdesign_native_reconstruction"):
    src=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign",run)
    res=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign",run)
    rj=os.path.join(res,"run.json"); d=json.load(open(rj))
    rh=hashlib.sha256(open(rj,'rb').read()).hexdigest()
    y=open(os.path.join(src,"run.yaml")).read()
    match=f"sha256: {rh}" in y
    cfg=f"configs/task_014_fxi_igdesign_cdr_redesign/{run}.json"
    ch=hashlib.sha256(open(os.path.join(A,cfg),'rb').read()).hexdigest()
    cfgmatch= f"config_sha256: {ch}" in y
    rep=os.path.exists(os.path.join(res,"report.md"))
    print(f"{run}: status={d['status']:9s} run.json-yaml-hash-match={match} config-hash-match={cfgmatch} report={rep}")
    ok &= match and cfgmatch and rep
# bundle sanity
res2=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
cand=list(csv.DictReader(open(os.path.join(res2,"candidates.csv"))))
short=list(csv.DictReader(open(os.path.join(res2,"shortlist.csv"))))
m=json.load(open(os.path.join(res2,"metrics.json")))
n_eval=sum(1 for c in cand if c["status"]=="evaluated")
assert n_eval==10 and len(short)==11 and m["candidate_counts"]["shortlist"]==10
fasta=open(os.path.join(res2,"designed_sequences.fasta")).read().count(">")
print(f"run_002 bundle: candidates={len(cand)} evaluated={n_eval} shortlist={len(short)} fasta_records={fasta} — consistent")
print("ALL CHECKS:", "PASS" if ok else "FAIL")
