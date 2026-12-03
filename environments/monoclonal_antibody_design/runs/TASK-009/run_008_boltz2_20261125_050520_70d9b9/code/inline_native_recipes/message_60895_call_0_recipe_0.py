import json, subprocess
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
p=ROOT+"/execution/plan.json"
d=json.load(open(p))
st={s["id"]:s for s in d["stages"]}
# S1, S2, S3 each get real declared output artifacts (distinct paths, no collisions)
st["S1_verify_inputs"]["outputs"]=[{"path":"execution/S1_verify_gate.json"}]
st["S2_collect_verified"]["outputs"]=[{"path":"execution/S2_collection_manifest.json"}]
# S3 outputs: a dedicated benchmark evidence file distinct from bundle files
st["S3_matched_benchmark"]["outputs"]=[{"path":"execution/S3_benchmark_evidence.json"}]
st["S4_emit_bundle"]["outputs"]=[
  {"path":"trem2_results/designed_sequences.fasta"},
  {"path":"trem2_results/shortlist.csv"},
  {"path":"trem2_results/metrics.json"},
  {"path":"trem2_results/benchmark_comparison.csv"},
  {"path":"trem2_results/report.md"},
  {"path":"trem2_results/reference_comparison.csv"}]
json.dump(d,open(p,"w"),indent=1)
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"import-plan","--file",p],capture_output=True,text=True)
print("import-plan",r.returncode,r.stdout.strip(),r.stderr[:300])
