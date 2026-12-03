import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
# verify review leaf record exists and hash
cand=RUN/"research/result_review_evidence_reviewer_leaf.json"
print("review leaf exists:",cand.exists())
if cand.exists():
    print("review leaf sha:",hashlib.sha256(cand.read_bytes()).hexdigest())
    d=json.loads(cand.read_text())
    print("keys:",list(d.keys()))
    print("native_run_id:",d.get("native_run_id"),"phase:",d.get("phase"),"verdict:",d.get("verdict"),"findings:",len(d.get("findings",[])))
# verify comparison addendum
comp=Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign/comparison.md")
txt=comp.read_text()
print("comparison addendum present:","Campaign subagent run: run_001_subagent_20261128T051639Z" in txt, "size",comp.stat().st_size)
# verify all 7 manifest artifact hashes
man=json.load(open(RUN/"execution/final_review_input_manifest.json"))
for a in man["artifacts"]:
    p=Path(a["path"]); print(p.name, p.exists(), hashlib.sha256(p.read_bytes()).hexdigest()==a["sha256"])
