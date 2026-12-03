import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
from sci_tools import terminal
st=json.loads(terminal(f"python3 {LED} --root {RUN} status")["output"])
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
man={"task_id":"task_013_c5_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
 "plan_sha256":st["plan_sha256"],"results_sha256":st["results_sha256"],
 "stage_validated_at":1795874335.7314668,
 "artifacts":[{"path":str(RUN/"results/c5_results"/f),"sha256":hashlib.sha256((RUN/"results/c5_results"/f).read_bytes()).hexdigest()} for f in files]+[
  {"path":str(RUN/"analysis/aar_evaluation.json"),"sha256":hashlib.sha256((RUN/"analysis/aar_evaluation.json").read_bytes()).hexdigest()},
  {"path":str(RUN/"analysis/scrmsd_analysis.json"),"sha256":hashlib.sha256((RUN/"analysis/scrmsd_analysis.json").read_bytes()).hexdigest()},
  {"path":str(RUN/"research/antigen_researcher_reaffirmation_leaf.json"),"sha256":hashlib.sha256((RUN/"research/antigen_researcher_reaffirmation_leaf.json").read_bytes()).hexdigest()}],
 "repair":"Fresh result review required after versioned ledger rebuild and corrected antigen reaffirmation sa-0-41d1507e; scientific artifacts unchanged."}
p=RUN/"execution/final_review_repair_manifest.json"; p.write_text(json.dumps(man,indent=2))
print("manifest:",p,"artifacts:",len(man["artifacts"]))
print("plan",man["plan_sha256"][:12],"results",man["results_sha256"][:12])
