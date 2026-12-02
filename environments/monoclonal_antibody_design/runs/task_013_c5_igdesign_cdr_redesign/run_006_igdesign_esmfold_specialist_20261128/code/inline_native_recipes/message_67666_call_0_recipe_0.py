import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
# For each required output path at root, create a symlink to the verified bundle file (single source of truth)
import os
for f in files:
    link=RUN/f
    target=RUN/"results/c5_results"/f
    if not link.exists():
        os.symlink("results/c5_results/"+f, link)
    print(f,"symlink ->",os.readlink(link))
# evidence for S6 must cover required deliverable paths too - revalidate with both paths
sh=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
ev=json.loads((RUN/"execution/evidence/S6_report.json").read_text())
ev["artifacts"]=[{"path":f,"sha256":sh(RUN/"results/c5_results"/f)} for f in files]+[{"path":"results/c5_results/"+f,"sha256":sh(RUN/"results/c5_results"/f)} for f in files]
(RUN/"execution/evidence/S6_report.json").write_text(json.dumps(ev,indent=2))
print("updated S6 evidence with canonical paths")
