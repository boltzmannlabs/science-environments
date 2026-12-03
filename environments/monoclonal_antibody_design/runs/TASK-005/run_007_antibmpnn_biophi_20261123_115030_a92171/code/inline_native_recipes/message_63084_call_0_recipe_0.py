import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text())
# Ensure canonical deliverable files exist at run_001 paths and are byte-identical to validated results
pairs=[('results/benchmark_comparison.csv','run_001_antibmpnn_interface_refinement/benchmark_comparison.csv'),
       ('results/metrics.json','run_001_antibmpnn_interface_refinement/metrics.json'),
       ('results/shortlist.csv','run_001_antibmpnn_interface_refinement/shortlist.csv'),
       ('report.md','run_001_antibmpnn_interface_refinement/report.md'),
       ('results/verification.json','run_001_antibmpnn_interface_refinement/designed_sequences.fasta')]
# last pair is wrong (designed_sequences is copied from original). handle separately
for src,rel in pairs[:4]:
    s=REC/src; d=REC/rel
    if sha(s)!=sha(d) if d.exists() else True:
        import shutil; shutil.copy2(s,d)
    print(rel,"exists",d.exists(),"sha match",sha(s)==sha(d))
# designed_sequences already copied from ORIG and verified
# Now: add validated evidence for the canonical paths by re-declaring output paths via replace-stage.
# Invalidate the two packaging stages (benchmark_comparison, benchmark_recovery) and result_review
r=run('invalidate','--stage','benchmark_comparison','--reason','Canonical deliverables must be validated at exact run_001 required-output paths, not only results/ copies; versioned replacement with identical bytes')
print("invalidate:",r.returncode,r.stdout.strip()[:300])