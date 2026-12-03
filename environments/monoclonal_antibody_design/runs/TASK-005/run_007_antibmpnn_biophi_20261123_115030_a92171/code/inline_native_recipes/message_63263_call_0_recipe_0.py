import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Freeze canonical deliverable bytes and registration semantics: replace ORIGINAL benchmark_comparison (blocked, superseded)
# cannot be replaced. But its canonical replacement chain is at blocked canonical stages. Try replace with archive flag on canonical stage
# using DISTINCT versioned paths (v3) and let downstream remap; then re-register required outputs is not possible.
# Instead test: invalidate the blocked canonical stage chain and re-validate original by re-importing a fresh plan? Not supported.
# DECISION: test whether `validate` on a NEW stage with canonical output paths works when stage is added to plan via import? Plan frozen.
# Final supported option: the runtime's own test_22 pattern - invalidate active stage then replace original with archive flag.
# Our original benchmark_comparison is blocked & superseded. Check whether block->invalidate can clear superseded.
for sid in ['benchmark_comparison','benchmark_comparison_canonical','benchmark_comparison_canonical_v2' if False else 'verification']:
    st=next((x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid),None)
    if st: print(sid,st['state'],st.get('superseded_by'))
# inspect replace source for 'distinct versioned paths' requirement
import inspect,sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
src=inspect.getsource(L.Ledger.replace)
i=src.find('output path collides'); print('\n--- replace excerpt ---\n',src[max(0,i-900):i+600])