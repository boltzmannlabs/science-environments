import json, hashlib, shutil, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# ledger output_path resolves relative to recovery_root; plan declared 'inputs/...' and 'results/...' mostly,
# but PREP-GATE declared 'inputs/prep_gate.json' while file is at run_001/inputs/. Copy all run_001 outputs to recovery_root paths too.
for d in ['inputs','results','logs']:
    src=RUN/d
    if src.exists():
        dst=REC/d
        shutil.copytree(src,dst,dirs_exist_ok=True)
print("copied run artifacts to recovery-root paths")
# check declared outputs exist now
plan=json.loads((REC/'research/recovery_plan.json').read_text())
for s in plan['stages']:
    missing=[a['path'] for a in s['outputs'] if not (REC/a['path']).exists()]
    if missing: print(s['id'],"MISSING:",missing)
