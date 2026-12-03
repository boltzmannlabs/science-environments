from sci_tools import terminal
import json, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
RR=f"{ROOT}/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=f"{RR}/research_records/benchmark_analyst_research_001_import.json"
# Use stable criteria_freeze artifact only (self-reference avoided)
d=json.load(open(c))
d["artifacts"]=[{"path":f"{RR}/criteria_freeze.json","sha256":sha(f"{RR}/criteria_freeze.json"),"role":"criteria_freeze"}]
json.dump(d,open(c,'w'),indent=2)
r=terminal(f"{LED} import-return --file {c} 2>&1",timeout=30)
print(r["output"][:600])
r=terminal(f"{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'])\"",timeout=30)
print(r["output"])
