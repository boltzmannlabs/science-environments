import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
plan=json.load(open(str(RUN/"execution/plan.json")))
aar_def=plan["endpoints"][0]["definition"]; scr_def=plan["endpoints"][1]["definition"]
sh=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev={"outcome":"success","summary":"Verified required deliverables at task-required c5_results/ paths (unchanged bytes symlinked to validated bundle); 10 FASTA records, 4 unique ranked candidates, 202 samples, zero protected mutations","artifacts":[{"path":"c5_results/"+f,"sha256":sh(RUN/"results/c5_results"/f)} for f in files],
 "endpoints":[{"id":"native_aar","status":"computed","value":0.6667,"definition":aar_def,"control_id":"native_in_evaluator","evidence_path":"c5_results/metrics.json"},
              {"id":"structural_consistency","status":"computed","value":0.263,"definition":scr_def,"control_id":"same_predictor_native_model","evidence_path":"c5_results/metrics.json"}]}
(RUN/"execution/evidence/S6_report_v2.json").write_text(json.dumps(ev,indent=2))
print("evidence ready")
