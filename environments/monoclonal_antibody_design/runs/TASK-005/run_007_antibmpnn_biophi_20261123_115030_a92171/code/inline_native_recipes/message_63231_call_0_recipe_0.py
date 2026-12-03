import json, hashlib, sqlite3, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
# Check: completion's active_evidence comes from stages.superseded_by IS NULL completed stages.
# benchmark_comparison (blocked) is superseded by benchmark_comparison_canonical (blocked). Both inactive.
# If we invalidate canonical chain and re-validate ORIGINAL benchmark_comparison with evidence including canonical paths,
# original declares results/ outputs -> cannot add extra as outputs but completion only reads evidence artifacts.
# Plan: invalidate original benchmark_comparison? It's blocked + superseded -> no.
# Instead: block canonicals are already blocked; can we validate the ORIGINAL blocked benchmark_comparison after clearing superseded_by? Not supported.
# Try: record canonical files as artifacts of a NEW manual stage with those exact outputs (new stage id, no replacement needed)
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
print(run('status').stdout[:200])
print("\nready:",json.loads(run('status').stdout)['ready'])