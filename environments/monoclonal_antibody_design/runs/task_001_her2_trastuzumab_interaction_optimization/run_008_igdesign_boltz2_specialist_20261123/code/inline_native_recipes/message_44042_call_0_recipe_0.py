import json, hashlib
from pathlib import Path
R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = R/"run_002_igdesign_codesign"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
man = json.load(open(RUN/"inputs/env_publication_manifest.json"))
ev = {"outcome": "success",
 "summary": f"S9: run package published into the environment repo per ENVIRONMENT_SPEC.md (76 files, no commits/pushes, run_001 untouched): configs/task_001.../run_002_igdesign_codesign.json (5 Agent-Scientist keys); src/task_001.../run_002_igdesign_codesign/ (workflow.md, run.yaml, code/ 13 drivers, inputs/ incl. execution_records full_config.json+tool_details.json+run_files.csv and saved_artifacts.csv, logs/ with exactly two md files); results/task_001.../run_002_igdesign_codesign/ (run.json, report.md, candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv, structures/ 9 trimer models, raw/ metrics jsons + prodigy pairs + igdesign library, her2_results/ full bundle). Benchmark comparison.md updated additively with the run_002 section (run_001 content preserved; new sha256 9b95589a...). Publication manifest records every file hash.",
 "artifacts": [
  {"path": "run_002_igdesign_codesign/inputs/env_publication_manifest.json", "sha256": sha(RUN/"inputs/env_publication_manifest.json")},
  {"path": "run_002_igdesign_codesign/code/s9_publish.py", "sha256": sha(RUN/"code/s9_publish.py")},
 ],
 "endpoints": []}
json.dump(ev, open(R/"S9_evidence.json","w"), indent=2)
print("S9 evidence written")
