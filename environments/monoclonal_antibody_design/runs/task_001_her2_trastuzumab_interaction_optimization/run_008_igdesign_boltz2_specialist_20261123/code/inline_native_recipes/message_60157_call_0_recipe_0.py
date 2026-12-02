import json, hashlib
from pathlib import Path
TR = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent")
R = TR/"execution"
pairs = [
 ("sa-0-13eeb670", "antigen_researcher_reaffirmation_v1.json", "antigen_researcher_record.json"),
 ("sa-1-6f7568c3", "benchmark_analyst_reaffirmation_v1.json", "benchmark_analyst_record.json"),
 ("sa-2-70f8dcf6", "tool_scout_reaffirmation_v1.json", "tool_scout_record.json"),
]
for old, newname, oldname in pairs:
    new = json.load(open(TR/"research_reaffirmation_20261125"/newname))
    oldrec = json.load(open(R/"research_returns"/oldname))
    nf = new.get('findings',[]); of = oldrec.get('findings',[])
    same = json.dumps(nf,sort_keys=True)==json.dumps(of,sort_keys=True)
    print(f"{old}: new worker={new.get('worker')} phase={new.get('phase')} native={new.get('native_run_id')} findings={len(nf)}/{len(of)} byte_identical={same}")
    print('  new artifacts:', [(Path(a['path']).name, a['sha256'][:12]) for a in new.get('artifacts',[])])
    print('  keys:', sorted(k for k in new if k not in ('findings',)))
