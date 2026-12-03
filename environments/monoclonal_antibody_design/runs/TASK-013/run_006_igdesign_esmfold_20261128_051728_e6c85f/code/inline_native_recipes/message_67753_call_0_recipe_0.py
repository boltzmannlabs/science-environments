import os, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
files=["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]
os.makedirs(RUN/"c5_results",exist_ok=True)
for f in files:
    old=RUN/f
    if old.is_symlink() or old.exists(): os.remove(old)  # remove misplaced root-level link
    link=RUN/"c5_results"/f
    if not link.exists() and not link.is_symlink():
        os.symlink("../../results/c5_results/"+f, link)
    p=link.resolve()
    print(f, p.is_file(), hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.is_file() else "MISSING")
