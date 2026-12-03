from pathlib import Path
import hashlib
paths = [
 Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/report.md"),
 Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_001_her2_trastuzumab_interaction_optimization/run_002_igdesign_codesign/her2_results/report.md"),
 Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/her2_results/report.md"),
]
for p in paths:
    t = p.read_text()
    marker = "\n---\n\n## Erratum (post-review"
    i = t.find(marker)
    assert i != -1, p
    p.write_text(t[:i].rstrip() + "\n")
    print("reverted:", p.parent.name, hashlib.sha256(p.read_bytes()).hexdigest()[:16])
