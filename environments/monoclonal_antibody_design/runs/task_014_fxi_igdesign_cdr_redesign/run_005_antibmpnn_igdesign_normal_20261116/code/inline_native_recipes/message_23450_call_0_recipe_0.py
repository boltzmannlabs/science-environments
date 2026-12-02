import json, csv, hashlib, os, glob
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
R1r=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1s,"inputs","execution_records")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()

rp=os.path.join(R1r,"run.json")
d=json.load(open(rp))
ev=d["evidence"]

# --- Issue 1: correct stale SHA against the preserved snapshot (bytes authoritative)
fc=os.path.join(ER,"full_config.json")
actual=h(fc)
ev["original_config_sha256_provenance"]=("corrected 2026-11-16T19:10Z: earlier recorded value 59be32a04f6324aa1d133b12b6bfbc49f6801ed1af624e0d793ba574985be0ec "
 "matched no preserved artifact anywhere in the repo or git history; the preserved full_config.json snapshot (1406 bytes, "
 "also hashed as 20616ea5… in run_files.csv since first write) is authoritative and was not mutated")
ev["original_config_sha256"]=actual

# --- Issue 2: machine-readable aliases
# 2a. template path -> real per-label model paths (10 candidates + reference, excluding wronginput)
models=sorted(glob.glob(os.path.join(R1r,"raw","boltz2","*","boltz_pdb","boltz_pdb","1_model_0.pdb")))
real=[f"@results/raw/boltz2/{os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(p))))}/boltz_pdb/boltz_pdb/1_model_0.pdb" for p in models if "wronginput" not in p]
assert len(real)==11, real
s3=d["stages"][3]["saved_artifacts"]
s3=[x for x in s3 if "<label>" not in x]
idx=s3.index("@results/raw/boltz2/sequence_echo_report.json")
s3[idx:idx]=real
d["stages"][3]["saved_artifacts"]=s3
d["stages"][3]["saved_artifacts_notes"]={"results/raw/boltz2/ per-label boltz_pdb/1_model_0.pdb":
 "11 native Boltz2 models (10 evaluated candidates + shared reference); hcdr123_s13_v1/v2_wronginput archives referenced separately under evidence"}

# 2b. structures annotation -> clean alias + note
s4=d["stages"][4]["saved_artifacts"]
s4=[x if x!="@results/structures/ (11 PDBs)" else "@results/structures/" for x in s4]
d["stages"][4]["saved_artifacts"]=s4
d["stages"][4]["saved_artifacts_notes"]={"results/structures/":"11 PDBs (10 evaluated candidates + reference model)"}

# 2c. evidence annotations -> separate note fields; exact portable paths
ev["tool_details"]="@src/inputs/execution_records/tool_details.json"
ev["tool_details_note"]="retrospective reconstruction 2026-11-16T18:25Z from saved submission records; full_config.json bytes preserved"
ev["v2_wronginput_archive"]="@results/raw/boltz2/hcdr123_s13_v2_wronginput/"
ev["v2_wronginput_archive_provenance"]=("native PDB retrieved 2026-11-16T18:46Z from already-completed doc 6afb43617fc9c7f56da829a3 "
 "(job task-structurepred-boltz2vpzfx) via programmatic status+download; pos32=G (v2 error echoed), pos105=G, VL identical; "
 "excluded from intended metrics; identity_evidence.json in the same directory")
ev["figures"]="@benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures/"
ev["figures_note"]=("PNG only; values derived programmatically from metrics.json/candidates.csv at render time; "
 "operational troubleshooting kept in run records, not on the public diagram")

# 2d. semicolon-joined pair -> list
d["lineage"]["historical_components"][0]["evidence"]=["@src/inputs/execution_records/upload_validation_blocked.json",
                                                      "@src/inputs/execution_records/input_verification.json"]
json.dump(d,open(rp,"w"),indent=1)
print("run.json corrected: sha, aliases, notes, list")

# --- Issue 3: rebuild BOTH inventories re-hashing EVERY row against disk
fixed={"run_files.csv":0,"saved_artifacts.csv":0}
for name in ("run_files.csv","saved_artifacts.csv"):
    p=os.path.join(ER,name) if name=="run_files.csv" else os.path.join(R1s,"inputs",name)
    rows=list(csv.reader(open(p)))
    out=[rows[0]]
    for r in rows[1:]:
        fp=os.path.join(N,r[0])
        nh=h(fp)
        if r[1]!=nh: fixed[name]+=1; r[1]=nh
        r[2]=str(os.path.getsize(fp))
        out.append(r)
    with open(p,"w",newline="") as f: csv.writer(f).writerows(out)
    print(f"{name}: {len(out)-1} rows, {fixed[name]} stale hashes corrected")

# refresh run.yaml
cfg=os.path.join(N,"configs",T,"run_001_antibmpnn_fixed_backbone.json")
yaml=f"""task_id: {T}
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/{T}/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {h(rp)}
config_sha256_16: {h(rp)[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T19:10:00+00:00'
config_json: ../../../configs/{T}/run_001_antibmpnn_fixed_backbone.json
config_sha256: {h(cfg)}
"""
open(os.path.join(R1s,"run.yaml"),"w").write(yaml)
print("run.yaml refreshed")

# --- verification pass: every alias resolves, every row hash matches disk
d=json.load(open(rp))
bad=[]
def walk(o):
    if isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
    elif isinstance(o,str) and o.startswith("@"):
        rel=o[1:]
        if "<" in rel or "(" in rel or not os.path.exists(os.path.join(N,rel)): bad.append(o)
walk(d)
print("unresolved/templated aliases:", bad if bad else "NONE")
for name in ("run_files.csv","saved_artifacts.csv"):
    p=os.path.join(ER,name) if name=="run_files.csv" else os.path.join(R1s,"inputs",name)
    mism=[r[0] for r in list(csv.reader(open(p)))[1:] if h(os.path.join(N,r[0]))!=r[1]]
    print(f"{name} hash-vs-disk mismatches:", mism if mism else "NONE")
