from sci_tools import terminal
import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
B=f"{ROOT}/chimera_cdr_results"
plan=json.load(open(f"{ROOT}/.execution/plan_v1.json"))
defs={e['id']:e for e in plan['endpoints']}
ep=dict(defs['EP_BENCH_CMP'])
ep["status"]="computed";ep["value"]={"comparison":"chimera_cdr_results/benchmark_comparison.csv assembled with executed Tier A K=1 rows and source-reported 292-set MEAN/RAAD rows, all scope-labelled"}
ep["evidence_path"]="chimera_cdr_results/benchmark_comparison.csv"
evF={"stage":"FINAL_package_and_benchmark_doc","outcome":"success",
 "summary":"Consolidated chimera_cdr_results bundle with five required deliverables; scope-labelled benchmark comparison; model-ranked K=1 shortlist with native-recovery caveat; W2 structural metrics labelled by construction.",
 "artifacts":[{"path":os.path.join(B,f),"sha256":sha(os.path.join(B,f))} for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]],
 "endpoints":[ep]}
pF=f"{ROOT}/work/final_evidence.json";json.dump(evF,open(pF,'w'),indent=2)
r=terminal(f"""
sleep 6
{LED} reconcile 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print([(x['stage'],x['state']) for x in d['changes']])"
{LED} validate --stage W2_S4_package --evidence {ROOT}/work/w2s4_evidence.json 2>&1
echo '=== ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;print([x['id'] for x in json.load(sys.stdin)])"
""", timeout=60)
print(r["output"][:2000])
