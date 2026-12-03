import json, hashlib, shutil
from pathlib import Path
from sci_tools import terminal
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
EX=RUN/".execution"
# backup
bak=RUN/"execution/ledger_backups/repair_20261128T134526Z"
bak.mkdir(parents=True,exist_ok=True)
for f in ["ledger.sqlite3","ledger.sqlite3-shm","ledger.sqlite3-wal"]:
    p=EX/f
    if p.exists(): shutil.copy2(p,bak/f); print("backed up",f)
# move live DB aside
for f in ["ledger.sqlite3","ledger.sqlite3-shm","ledger.sqlite3-wal"]:
    p=EX/f
    if p.exists(): p.rename(bak/(f+".pre_repair"))
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
TASK="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign.md"
r=terminal(f"python3 {LED} --root {RUN} init --task-id task_013_c5_igdesign_cdr_redesign --task-file {TASK} "
 "--required-output c5_results/designed_sequences.fasta --required-output c5_results/shortlist.csv "
 "--required-output c5_results/metrics.json --required-output c5_results/benchmark_comparison.csv "
 "--required-output c5_results/report.md")
print("INIT:",r["output"][:400])
