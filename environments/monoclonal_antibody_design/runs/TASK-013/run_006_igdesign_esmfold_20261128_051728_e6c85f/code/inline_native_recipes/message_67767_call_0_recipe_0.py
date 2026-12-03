import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
man={"task_id":"task_013_c5_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
 "plan_sha256":"da4cfa655dbde0d4a526f68ac4d106a8efbacbe73df900d5ba4a6e10e8986174",
 "results_sha256":"14b782c09ac186e074117dd5529a9a00a3d7aaad6a366321e18f00d6380dadae",
 "artifacts":[{"path":str(RUN/"results/c5_results"/f),"sha256":hashlib.sha256((RUN/"results/c5_results"/f).read_bytes()).hexdigest()} for f in files]+[
  {"path":str(RUN/"analysis/aar_evaluation.json"),"sha256":hashlib.sha256((RUN/"analysis/aar_evaluation.json").read_bytes()).hexdigest()},
  {"path":str(RUN/"analysis/scrmsd_analysis.json"),"sha256":hashlib.sha256((RUN/"analysis/scrmsd_analysis.json").read_bytes()).hexdigest()}],
 "scope":"Independent result review of a completed fresh Task 13 IgDesign reconstruction run: verify artifact identity/hashes, protected-region preservation, AAR convention and scope separation, scRMSD comparator/atoms/fit/units, shortlist uniqueness, benchmark scope; no scientific rerun."}
(RUN/"execution/final_review_input_manifest.json").write_text(json.dumps(man,indent=2))
print(json.dumps({"manifest":str(RUN/"execution/final_review_input_manifest.json"),"artifacts":len(man["artifacts"]),
                  "results_sha256":man["results_sha256"]}))
