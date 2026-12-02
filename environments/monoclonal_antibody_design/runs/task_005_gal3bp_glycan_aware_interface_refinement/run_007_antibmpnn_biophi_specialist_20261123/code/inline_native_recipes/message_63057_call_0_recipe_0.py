import json, shutil, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# copy frozen designed sequences (preserved identity) into required bundle path; verify hash
src=ORIG/'results/designed_sequences.fasta'; dst=RUN/'designed_sequences.fasta'
shutil.copy2(src,dst)
print("designed_sequences.fasta sha:",hashlib.sha256(dst.read_bytes()).hexdigest()[:16])
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
st=json.loads(run('status').stdout)
print("completion reasons:",json.dumps(st['completion']['reasons'],indent=1))