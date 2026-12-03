import json, os, hashlib, csv
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
R1r=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1s,"inputs","execution_records")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()

# 1) run_files.csv + saved_artifacts.csv: add v2 archive files
v2dir_rel=f"results/{T}/run_001_antibmpnn_fixed_backbone/raw/boltz2/hcdr123_s13_v2_wronginput"
adds=[(f"{v2dir_rel}/boltz_pdb/boltz_pdb/1_model_0.pdb","wrong-input evidence (v2 native PDB)"),
      (f"{v2dir_rel}/identity_evidence.json","wrong-input evidence identity/job/billing record")]
for csvf,extra in (("run_files.csv",None),("saved_artifacts.csv",None)):
    p=os.path.join(ER,csvf) if csvf=="run_files.csv" else os.path.join(R1s,"inputs",csvf)
    rows=list(csv.reader(open(p)))
    have={r[0] for r in rows[1:]}
    for rel,role in adds:
        if rel not in have:
            fp=os.path.join(N,rel)
            rows.append([rel,h(fp),str(os.path.getsize(fp))]+([role] if csvf=="saved_artifacts.csv" else []))
    with open(p,"w",newline="") as f: csv.writer(f).writerows(rows)
    print(csvf,"->",len(rows)-1,"rows")

# 2) run.json evidence links
rp=os.path.join(R1r,"run.json")
d=json.load(open(rp))
d["evidence"]["v2_wronginput_archive"]=("results/raw/boltz2/hcdr123_s13_v2_wronginput/ — native PDB retrieved 2026-11-16T18:46Z "
 "from already-completed doc 6afb43617fc9c7f56da829a3 (job task-structurepred-boltz2vpzfx) via programmatic status+download; "
 "pos32=G (v2 error echoed), pos105=G, VL identical; excluded from intended metrics")
json.dump(d,open(rp,"w"),indent=1)

# 3) refresh run.yaml hashes
cfg=os.path.join(N,"configs",T,"run_001_antibmpnn_fixed_backbone.json")
yaml=f"""task_id: {T}
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/{T}/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {h(rp)}
config_sha256_16: {h(rp)[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T18:50:00+00:00'
config_json: ../../../configs/{T}/run_001_antibmpnn_fixed_backbone.json
config_sha256: {h(cfg)}
"""
open(os.path.join(R1s,"run.yaml"),"w").write(yaml)
print("run.json evidence + run.yaml hashes refreshed")

# 4) agent log already appended earlier this turn; add figure-fix line
with open(os.path.join(R1s,"logs","agent_scientist_log.md"),"a") as f:
    f.write("- 18:5x — Visual audit fix: right-panel title wrapped/shortened (no clipping, verified by "
            "canvas-bbox scan + 12px border pixel scan, both zero edge ink); workflow figure redrawn as two "
            "parallel lanes -> shared selection -> shared Boltz2 evaluation -> shared scRMSD -> per-lane metric "
            "outputs; run_001 AAR labels grounded to candidates.csv maxima 0.6923/0.7241 (best of 20).\n")
print("log appended")
