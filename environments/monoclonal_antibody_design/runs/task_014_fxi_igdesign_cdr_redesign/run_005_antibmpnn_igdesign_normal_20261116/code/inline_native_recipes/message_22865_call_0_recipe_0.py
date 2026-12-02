import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
# agent log append
lg=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/logs/agent_scientist_log.md")
addendum="""
- 17:5x-18:2x — Echo audit escalation (user): literal-request audit proved the s13
  Boltz2 v1 submission carried an agent transcription error at 0-based pos105
  (intended G, typed A; platform CSV + saved payload agree on G; returned model
  faithfully echoed the wrong input). A first manual retry (v2,
  6afb43617fc9c7f56da829a3) introduced a second error at pos32 (A->G) — also
  preserved as wrong-input evidence. Corrected v3 submitted PROGRAMMATICALLY
  from the saved payload JSON with pre-submit equality assertions (pattern:
  scratch/task014_submit_s13_corrected.py, after task009 precedent):
  doc 6afb44b47426d09ad749d5fe, returned model verified 227/227 residues
  identical to the intended candidate. Echo now 10/10 exact; scRMSD, bundle,
  metrics, report, run.json, registry and hashes all regenerated.
  Lesson enforced platform-wide: never hand-type protein sequences into tool
  arguments; submit programmatically from saved authoritative sources only.
"""
open(lg,"a").write(addendum)
# execution summary patch
es=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/logs/execution_summary.md")
t=open(es).read()
t=t.replace("Echo 10/10 VL, 9/10 VH exact\n  (hcdr123_s13 single-position G->A flagged); framework fit 0.23-0.47 A;",
 "Echo 10/10 exact after corrected s13 v3\n  (v1/v2 wrong-input evidence excluded; v3 doc 6afb44b47426d09ad749d5fe verified 227/227); framework fit 0.23-0.47 A;")
t=t.replace("Open flag: s17 ambiguous submission (no doc_id; adoptable additively if the\nplatform ever reports it — possible single duplicate charge acknowledged).",
 "Open flag: s17 ambiguous submission (no doc_id; adoptable additively if the\nplatform ever reports it — possible single duplicate charge acknowledged).\ns13 lineage closed: v1/v2 wrong-input outputs preserved as excluded evidence;\nv3 verified and adopted; echo 10/10 exact.")
open(es,"w").write(t)
# re-hash run.json + config into run.yaml
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
h=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
rh=h(os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json"))
ch=h(os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json"))
yaml=f"""task_id: task_014_fxi_igdesign_cdr_redesign
run_id: run_001_antibmpnn_fixed_backbone
config:
  path: ../../../results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/run.json
  sha256: {rh}
config_sha256_16: {rh[:16]}
status: completed
workflow_id: antibmpnn_fixed_backbone_cdr_redesign
consolidated_utc: '2026-11-16T18:30:00+00:00'
config_json: ../../../configs/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone.json
config_sha256: {ch}
"""
open(os.path.join(R,"run.yaml"),"w").write(yaml)
print("logs + run.yaml updated; run.json sha256:", rh[:16])
