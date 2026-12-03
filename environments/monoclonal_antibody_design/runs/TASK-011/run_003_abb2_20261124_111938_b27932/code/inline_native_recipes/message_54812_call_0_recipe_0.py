import json, hashlib, csv
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
rows=list(csv.DictReader(open(R+'/results/benchmark_comparison_v3.csv')))
# count executed/reference rows by scope
print('rows',len(rows))
ev={"outcome":"success","summary":"Reconciliation re-registration of the executed 41-row benchmark comparison table. Executed AAR and scRMSD values are kept separate from released-CSV positive-control values (ABB2/ABB3/ABB3-LM/ESMFold) with explicit protocol/scope labels. Released values are reference context, not head-to-head comparisons. Executed antigen conditioning used 6PPG IL-17F chain F; exact IL-17A target-conditioned evidence is unavailable.",
 "artifacts":[{"path":"results/benchmark_comparison_v3.csv","sha256":sha(R+'/results/benchmark_comparison_v3.csv')}],
 "endpoints":[{"id":"ep_benchmark_reference_comparison","status":"computed","definition":"Side-by-side of executed AAR/scRMSD with released CSV positive-control values (ABB2/ABB3/ABB3-LM/ESMFold rows), kept as reference context with explicit protocol-scope labels","control_id":"ctl_native_reference","evidence_path":"results/benchmark_comparison_v3.csv","value":{"rows":len(rows),"scope_labels":sorted(set(r['scope'] for r in rows))[:8]}}]}
open(R+'/.execution/evidence_benchmark_v3.json','w').write(json.dumps(ev,indent=2))
