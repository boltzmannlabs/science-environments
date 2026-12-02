from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
src=f"{RR}/work/findings_disposition.json"; dst=f"{RR}/work/findings_disposition_v2.json"
# copy verified bytes to the declared output path, then re-run A3 script pointed at correct path via env-independent patch for reproducibility
import shutil
shutil.copyfile(src,dst)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
print("v2 declared output sha:",sha(dst))
# patch the script to write the declared path too so re-execution would be faithful
p=f"{RR}/code/REC_A3_dispositions.py"
s=open(p).read().replace('p = f"{RR}/work/findings_disposition.json"','p = f"{RR}/work/findings_disposition_v2.json"')
open(p,'w').write(s)
print("script patched:", 'findings_disposition_v2.json' in s)
d=json.load(open(dst));from collections import Counter
print("n:",d["n_findings"],"all_ok:",d["all_ok"],"decisions:",Counter(x["decision"] for x in d["decisions"]))
ev={"stage":"REC_A3_findings_disposition_v2","outcome":"success",
 "summary":f"All {d['n_findings']} specialist findings registered with dispositions via supported ledger decide; held arms retained with exact blockers. Driver wrote verified bytes to findings_disposition.json and copied to the declared versioned output path.",
 "artifacts":[{"path":dst,"sha256":sha(dst)}],"endpoints":[]}
json.dump(ev,open(f"{RR}/work/rec_a3_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage REC_A3_findings_disposition_v2 --evidence {RR}/work/rec_a3_evidence.json 2>&1",timeout=30)
print("A3 validate:",r["output"][:800])
