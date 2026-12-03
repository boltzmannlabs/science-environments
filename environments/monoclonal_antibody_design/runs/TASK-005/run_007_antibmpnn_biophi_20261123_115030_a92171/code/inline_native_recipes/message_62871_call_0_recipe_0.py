import json, hashlib, subprocess, fcntl, os
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
panel=json.loads((RUN/'inputs/frozen_panel.json').read_text())
prep=json.loads((RUN/'inputs/prep_gate.json').read_text())
# Build FASTA: two records per arm, name ARM_CHAIN; no concatenation
fa=RUN/'inputs/panel_chains.fa'
lines=[]
for e in panel['panel']:
    for ch in ('VH','VL'):
        lines.append(f">{e['arm']}_{ch} arm={e['arm']} chain={ch}")
        seq=e[ch]
        for i in range(0,len(seq),80): lines.append(seq[i:i+80])
fa.write_text("\n".join(lines)+"\n")
print("FASTA records:",sum(1 for l in lines if l.startswith('>')),"sha256",hashlib.sha256(fa.read_bytes()).hexdigest()[:16])

# RAM lock check (non-blocking); 23GB DB may need memory-mapping; available ~13.7GB -> use paging-friendly sqlite default
ramlock=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock")
lockfh=open(ramlock,'a')
try:
    fcntl.flock(lockfh, fcntl.LOCK_EX|fcntl.LOCK_NB)
    got=True
except OSError:
    got=False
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
    print("stdout tail:",r.stdout[-1500:])
    print("stderr tail:",r.stderr[-1500:])
    out=RUN/'results/oasis_humanness.xlsx'
    print("output exists:",out.exists(),out.stat().st_size if out.exists() else 0)
    (RUN/'logs/oasis_run_stdout.txt').write_text(r.stdout)
    (RUN/'logs/oasis_run_stderr.txt').write_text(r.stderr)
    fcntl.flock(lockfh, fcntl.LOCK_UN)
else:
    print("RAM lock busy - deferring OASis stage; will record blocker")
lockfh.close()