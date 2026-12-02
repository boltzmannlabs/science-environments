import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
code=(RUN/"code/build_bundle.py").read_bytes()
stage={"id":"S7_package","workflow":"wf_report","operation":"register_canonical_c5_results_deliverables","tool":"build_bundle.py (packaging registration only; no science rerun)","version":hashlib.sha256(code).hexdigest(),
 "inputs":[{"from_stage":"S6_report","path":"results/c5_results/report.md"}],
 "parameters":{"note":"register required deliverables at task-required c5_results/ paths via symlinks to verified bundle; bytes unchanged"},"seed":None,"depends_on":["S6_report"],
 "outputs":[{"path":"c5_results/designed_sequences.fasta"},{"path":"c5_results/shortlist.csv"},{"path":"c5_results/metrics.json"},{"path":"c5_results/benchmark_comparison.csv"},{"path":"c5_results/report.md"}],
 "required_endpoints":["native_aar","structural_consistency"],"kind":"manual"}
(RUN/"execution/replacement_stage_s7.json").write_text(json.dumps(stage,indent=2))
print("S7 spec ready")
