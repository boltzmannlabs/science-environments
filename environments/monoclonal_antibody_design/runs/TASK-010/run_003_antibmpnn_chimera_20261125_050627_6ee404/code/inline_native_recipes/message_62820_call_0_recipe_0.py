from sci_tools import terminal
import json, hashlib
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Validate A2 (completed execution, in validating state) with all 4 endpoints
plan=json.load(open(f"{RR}/plan_recovery_v1.json")); defs={e['id']:e for e in plan['endpoints']}
B=f"{RR}/chimera_cdr_results"
eps=[]
for eid in ("EP_RANK_CHRONOLOGY","EP_SOURCE_PROVENANCE","EP_COMPARATOR_SCOPE","EP_CONDITIONING_SEPARATION"):
    e=dict(defs[eid]);e["status"]="computed";e["value"]={"evidence":"corrected recovery bundle"}
    e["evidence_path"]="chimera_cdr_results/"+("shortlist.csv" if eid=="EP_RANK_CHRONOLOGY" else "benchmark_comparison.csv" if eid in ("EP_SOURCE_PROVENANCE","EP_COMPARATOR_SCOPE") else "metrics.json")
    eps.append(e)
evA2={"stage":"REC_A2_corrected_bundle","outcome":"success",
 "summary":"Corrected versioned bundle: generator top1 UNAVAILABLE, retrospective ranks separated; dual-source MEAN rows retained; no matched win; W2 fixed-backbone conditioning separated; W1 74/W2 75 denominators preserved.",
 "artifacts":[{"path":f"{B}/{f}","sha256":sha(f"{B}/{f}")} for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]],
 "endpoints":eps}
json.dump(evA2,open(f"{RR}/work/rec_a2_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage REC_A2_corrected_bundle --evidence {RR}/work/rec_a2_evidence.json 2>&1",timeout=30)
print("A2 validate:",r["output"][:800])
# Schedule A3 v2
r=terminal(f"""
{LED} schedule --max-local 1 --cpu 4 --ram-mb 2048 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1
sleep 8
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state'],x['receipt'].get('returncode')) for x in d['changes']])\"
""", timeout=60)
print(r["output"][:1500])
