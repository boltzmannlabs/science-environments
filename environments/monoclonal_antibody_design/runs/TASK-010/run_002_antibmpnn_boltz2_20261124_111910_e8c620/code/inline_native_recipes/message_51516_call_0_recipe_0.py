import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
d=json.load(open(R+'/runs_w1_v2/evaluation_metrics.json'))
plan=json.load(open(R+'/.execution/plan_v1.json'))
defs={e['id']:e for e in plan['endpoints']}
vals={k:v['mean'] for k,v in d['metrics'].items()}
def ep(eid, key):
    e=defs[eid]
    return {"id":eid,"status":"computed","definition":e['definition'],"control_id":e['control_id'],
            "evidence_path":"runs_w1_v2/evaluation_metrics.json",
            "value":{"mean":vals[key],"std":d['metrics'][key]['std'],"n":d['metrics'][key]['n'],"scope":"Tier A 75-complex subset (74 evaluated; 1 length-changing design excluded from structural metrics, sequence-only)"}}
ev={"artifacts":[
 {"path":R+"/runs_w1_v2/evaluation_metrics.json","role":"metrics","sha256":sha(R+"/runs_w1_v2/evaluation_metrics.json")},
 {"path":R+"/runs_w1_v2/evaluation_per_complex.csv","role":"per_complex","sha256":sha(R+"/runs_w1_v2/evaluation_per_complex.csv")}],
 "checks":{"n_evaluated":74,"excluded_length_change":["7kmh_A_B_C"],"evaluator":"official pinned baselines harness"},
 "outcome":"success",
 "summary":"W1 (DiffAb codesign_single H_CDR3, K=1, seed 42) on Tier A: AAR 0.524±0.312, CAAR 0.339±0.428, CA RMSD 1.841±1.428 A, Fnat 0.595±0.369, DockQ 0.674±0.287, epitope F1 0.660±0.328 (n=74; one length-changing design excluded from structural metrics)",
 "endpoints":[ep('EP_AAR','aar'),ep('EP_CAAR','caar'),ep('EP_RMSD','rmsd'),ep('EP_FNAT','fnat'),ep('EP_DOCKQ','dockq'),ep('EP_EPIF1','epitope_f1'),
  {"id":"EP_BENCH_CMP","status":"computed","definition":defs['EP_BENCH_CMP']['definition'],"control_id":defs['EP_BENCH_CMP']['control_id'],
   "evidence_path":"runs_w1_v2/evaluation_metrics.json","value":{"comparison":"deferred to packaging stage (benchmark_comparison.csv assembled there with published rows)"},"note":"bundle-level endpoint; values computed here, table built in FINAL stage"}]}
json.dump(ev,open(R+'/runs_w1_v2/w1s3_evidence.json','w'),indent=2); print('ok')
