import csv, hashlib, json, os
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R1s,"inputs","execution_records")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
changed=[
 (f"src/{T}/make_figures.py","figure generator (v3: data-derived labels, ops detail removed, ascending-text ranking)"),
 (f"benchmark/monoclonal_antibody_design/{T}/figures/results_comparison.png","public benchmark figure (regenerated)"),
 (f"benchmark/monoclonal_antibody_design/{T}/figures/workflow_results.png","public benchmark figure (regenerated, data-derived)"),
]
for name in ("run_files.csv","saved_artifacts.csv"):
    p=os.path.join(ER,name) if name=="run_files.csv" else os.path.join(R1s,"inputs",name)
    rows=list(csv.reader(open(p)))
    idx={r[0]:i for i,r in enumerate(rows)}
    for rel,role in changed:
        fp=os.path.join(N,rel)
        entry=[rel,h(fp),str(os.path.getsize(fp))]+([role] if name=="saved_artifacts.csv" else [])
        if rel in idx: rows[idx[rel]]=entry
        else: rows.append(entry)
    with open(p,"w",newline="") as f: csv.writer(f).writerows(rows)
    print(name,"->",len(rows)-1,"rows (changed entries refreshed)")
with open(os.path.join(R1s,"logs","agent_scientist_log.md"),"a") as f:
    f.write("- 18:5x — Supervisor visual audit round 2: workflow PNG now derives ALL displayed numbers at render time "
            "(run_002 1-shot HCDR123 corrected 0.715 -> 0.724 via aar.hcdr123_1shot.one_shot.overall_aar, same field as "
            "the numerical figure; run_001 best/mean from candidates.csv); operational troubleshooting (upload receipt, "
            "s13 v1/v2/v3 lineage) removed from the public diagram, retained in run evidence; ranking text now "
            "'ascending substitutions / ascending design score'. Both PNGs re-rendered, 0 border-ink pixels. "
            "Inventories re-hashed.\n")
# refresh run.json (evidence note) + run.yaml hashes since records changed
rp=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone","run.json")
d=json.load(open(rp))
d["evidence"]["figures"]="benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures/ (PNG only; values derived programmatically from metrics.json/candidates.csv at render time; operational troubleshooting kept in run records, not on the public diagram)"
json.dump(d,open(rp,"w"),indent=1)
cfg=os.path.join(N,"configs",T,"run_001_antibmpnn_fixed_backbone.json")
yaml=f"""task_id: {T}
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/{T}/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {h(rp)}
config_sha256_16: {h(rp)[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T19:00:00+00:00'
config_json: ../../../configs/{T}/run_001_antibmpnn_fixed_backbone.json
config_sha256: {h(cfg)}
"""
open(os.path.join(R1s,"run.yaml"),"w").write(yaml)
print("run.json evidence + run.yaml hashes refreshed")
