import subprocess, fcntl, hashlib, os
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
ramlock=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock")
lockfh=open(ramlock,'a')
got=False
try:
    fcntl.flock(lockfh,fcntl.LOCK_EX|fcntl.LOCK_NB); got=True
except OSError: pass
print("RAM lock acquired:",got)
if got:
    cmd=("cd " + str(RUN) + " && timeout 1200 env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV "
         "PYTHONPATH=/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi "
         "/home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi oasis inputs/panel_chains.fa "
         "--output results/oasis_humanness.xlsx "
         "--oasis-db /home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db "
         "--scheme kabat --cdr-definition kabat --min-percent-subjects 10 --summary")
    r=subprocess.run(["/bin/bash","-lc",cmd],capture_output=True,text=True,timeout=1260)
    print("OASis rc:",r.returncode)
    print("stdout tail:",r.stdout[-2000:]); print("stderr tail:",r.stderr[-2000:])
    (RUN/'logs/oasis_run_stdout.txt').write_text(r.stdout)
    (RUN/'logs/oasis_run_stderr.txt').write_text(r.stderr)
    out=RUN/'results/oasis_humanness.xlsx'
    print("output exists:",out.exists(),out.stat().st_size if out.exists() else 0)
    if out.exists(): print("sha256:",hashlib.sha256(out.read_bytes()).hexdigest())
    fcntl.flock(lockfh,fcntl.LOCK_UN)
lockfh.close()