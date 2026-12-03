from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
src=f"{NR}/chimera_cdr_results"
plan=json.load(open(f"{NR}/plan_single_target_v1.json"));defs={e['id']:e for e in plan['endpoints']}
e=dict(defs['EP_BENCH_SCOPE']);e.update({"status":"computed","value":{"evidence":"single-case scope-labelled benchmark comparison","case":"4g6j_H_L_A"},"evidence_path":"chimera_cdr_results/benchmark_comparison.csv"})
ev={"stage":"ST4_bundle_fix","outcome":"success","summary":"Five canonical single-case deliverables built from frozen candidate set and pinned evaluator; model-ranked top-1 separate from retrospective best-of-K; benchmark contextual with exact blocker.",
 "artifacts":[{"path":f"{src}/{f}","sha256":sha(f"{src}/{f}")} for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]],"endpoints":[e]}
json.dump(ev,open(f"{NR}/work/st4_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST4_bundle_fix --evidence {NR}/work/st4_evidence.json 2>&1",timeout=30);print("ST4:",r["output"][:400])
r=terminal(f"{LED} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;d=json.load(sys.stdin);print('complete',d['complete'],'reasons',d['reasons'],'sha',d['results_sha256'][:12])\"",timeout=30);print(r["output"])
