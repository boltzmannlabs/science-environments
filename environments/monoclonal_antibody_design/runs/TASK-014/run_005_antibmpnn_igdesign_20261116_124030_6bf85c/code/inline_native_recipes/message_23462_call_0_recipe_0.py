import csv, hashlib, os, json
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
R1r=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
ok=True
for name,p in (("run_files.csv",os.path.join(R1s,"inputs","execution_records","run_files.csv")),
               ("saved_artifacts.csv",os.path.join(R1s,"inputs","saved_artifacts.csv"))):
    rows=list(csv.reader(open(p)))
    mism=[r[0] for r in rows[1:] if h(os.path.join(N,r[0]))!=r[1] or int(r[2])!=os.path.getsize(os.path.join(N,r[0]))]
    print(f"{name}: {len(rows)-1} rows,", "ALL MATCH DISK" if not mism else f"MISMATCH {mism}")
    ok &= not mism
rp=os.path.join(R1r,"run.json"); cfg=os.path.join(N,"configs",T,"run_001_antibmpnn_fixed_backbone.json")
y=open(os.path.join(R1s,"run.yaml")).read()
cur=(h(rp) in y) and (h(cfg) in y)
print("run.yaml: run.json + config hashes current:", cur)
ok &= cur
d=json.load(open(rp))
match=d["evidence"]["original_config_sha256"]==h(os.path.join(R1s,"inputs","execution_records","full_config.json"))
print("original_config_sha256 == preserved snapshot:", match)
ok &= match
print("FINAL:", "PASS" if ok else "FAIL")
