from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/findings_disposition_v2.json"
d=json.load(open(p));print("n findings:",d["n_findings"],"all_ok:",d["all_ok"])
from collections import Counter
print("decisions:",Counter(x["decision"] for x in d["decisions"]))
ev={"stage":"REC_A3_findings_disposition_v2","outcome":"success",
 "summary":f"All {d['n_findings']} specialist findings registered with recorded dispositions via supported ledger decide; held arms retained with exact blockers.",
 "artifacts":[{"path":p,"sha256":sha(p)}],"endpoints":[]}
json.dump(ev,open(f"{RR}/work/rec_a3_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage REC_A3_findings_disposition_v2 --evidence {RR}/work/rec_a3_evidence.json 2>&1",timeout=30)
print("A3 validate:",r["output"][:800])
r=terminal(f"""
{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons'])\"
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('undecided findings:',[f['id'] for f in d['findings'] if not f.get('decision')]);print('stages:',[(s['id'],s['state']) for s in d['stages'] if not s['superseded_by']])\"
""", timeout=30)
print(r["output"][:2500])
