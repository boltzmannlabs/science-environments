from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=f"{RR}/work/chronology_evidence.json"
print("chronology exists:",__import__('os').path.exists(p),"sha:",sha(p)[:12] if __import__('os').path.exists(p) else None)
plan=json.load(open(f"{RR}/plan_recovery_v1.json"))
defs={e['id']:e for e in plan['endpoints']}
eps=[]
for eid in ("EP_RANK_CHRONOLOGY","CTRL_FREEZE_CRITERIA"):
    e=dict(defs[eid]); e["status"]="computed"; e["value"]={"evidence":"work/chronology_evidence.json","conclusion":"no_prospective_ordering_exists"}; e["evidence_path"]="work/chronology_evidence.json"
    eps.append(e)
ev={"stage":"REC_A1_chronology_verify","outcome":"success",
 "summary":"Chronology verified from immutable artifacts: W1 num_samples=1 and design_score=None in all 75 records; W2 one designed sample/case; no genuine pre-reference per-case ordering exists. Criteria freeze hashed before corrected artifact.",
 "artifacts":[{"path":p,"sha256":sha(p)}],"endpoints":eps}
f=f"{RR}/work/rec_a1_evidence.json"; json.dump(ev,open(f,'w'),indent=2)
r=terminal(f"{LED} validate --stage REC_A1_chronology_verify --evidence {f} 2>&1",timeout=30)
print(r["output"][:1000])
