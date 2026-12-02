import os, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
for f in files:
    link=RUN/"c5_results"/f
    if link.is_symlink(): os.remove(link)
    os.symlink("../results/c5_results/"+f, link)
    p=link.resolve()
    print(f, p.is_file(), hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.is_file() else "MISSING")
