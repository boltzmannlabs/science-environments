import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
code=(RUN/"code/build_bundle.py").read_bytes()
stage={"id":"S6_report_v2","workflow":"wf_report","operation":"build_and_readback_bundle_canonical_paths","tool":"build_bundle.py (versioned canonical-path registration; no science rerun)","version":hashlib.sha256(code+b"# v2 canonical c5_results paths").hexdigest(),
 "inputs":[{"from_stage":"S3_aar","path":"analysis/aar_evaluation.json"},{"from_stage":"S5_scrmsd","path":"analysis/scrmsd_analysis.json"}],
 "parameters":{"deliverables":["c5_results/"+f for f in files],"note":"same scientific bytes, canonical paths registered via symlinks to verified bundle"},"seed":None,
 "depends_on":["S3_aar","S5_scrmsd"],
 "outputs":[{"path":"c5_results/"+f} for f in files],
 "required_endpoints":["native_aar","structural_consistency"],"kind":"manual"}
(RUN/"execution/replacement_stage_s6_v2.json").write_text(json.dumps(stage,indent=2))
print("S6_report_v2 spec ready")
