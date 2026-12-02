import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
L=lambda p: R+'/'+p
plan=json.load(open(R+'/.execution/plan_v1.json'))
defs={e['id']:e for e in plan['endpoints']}
def ep(eid, val, path):
    e=defs[eid]
    return {"id":eid,"status":"computed","definition":e['definition'],"control_id":e['control_id'],
            "evidence_path":path,"value":val}
# W2_S0 evidence
ev0={"artifacts":[{"path":L('runs_w2/qual_v2/qualification_report.json'),"role":"qualification","sha256":sha(L('runs_w2/qual_v2/qualification_report.json'))}],
 "checks":{"pilot_complex":"2q8b_H_L_A","rc":0,"framework_integrity":"0 diffs outside H3"},
 "outcome":"success","summary":"AntiBMPNN qualification PASS: env abmpnn_gpu, entrypoint Running_AntiBMPNN_run.py, weights antibmpnn_020; pilot verified order-index fixed-position semantics and framework integrity"}
json.dump(ev0, open(L('runs_w2/qual_v2/w2s0_evidence.json'),'w'), indent=2)
# W2_S1 evidence
ev1={"artifacts":[{"path":L('runs_w2/antibmpnn_design_manifest.json'),"role":"designed_sequences_manifest","sha256":sha(L('runs_w2/antibmpnn_design_manifest.json'))}],
 "checks":{"complexes":75,"failed":0,"k":1,"seed":42,"model":"antibmpnn_020","fixed":"all residues outside CDR-H3 (order indices, gap-aware)"},
 "outcome":"success","summary":"AntiBMPNN fixed-backbone H3 redesign completed 75/75 Tier A complexes (K=1, seed 42, light+antigen chains fully fixed)"}
json.dump(ev1, open(L('runs_w2/w2s1_evidence.json'),'w'), indent=2)
# W2_S3 evidence with endpoints
d=json.load(open(L('runs_w2/eval_v2/evaluation_metrics.json')))
vals={k:v['mean'] for k,v in d['metrics'].items()}
ev3={"artifacts":[
  {"path":L('runs_w2/eval_v2/predictions_manifest.json'),"role":"pred_pt_dir","sha256":sha(L('runs_w2/eval_v2/predictions_manifest.json'))},
  {"path":L('runs_w2/eval_v2/evaluation_metrics.json'),"role":"metrics","sha256":sha(L('runs_w2/eval_v2/evaluation_metrics.json'))},
  {"path":L('runs_w2/eval_v2/evaluation_per_complex.csv'),"role":"per_complex","sha256":sha(L('runs_w2/eval_v2/evaluation_per_complex.csv'))}],
 "checks":{"n_evaluated":75,"mode":"fixed_backbone","evaluator":"official pinned baselines harness","rmsd":"0.0 by construction (native backbone kept; structural metrics measure the hypothesis, not a prediction)"},
 "outcome":"success",
 "summary":"W2 (AntiBMPNN fixed-backbone, K=1, seed 42) Tier A: AAR 0.410±0.170, CAAR 0.258±0.291; structural metrics (RMSD 0.0, Fnat 0.920, DockQ 0.920, epitope F1 1.0) follow from the fixed-native-backbone hypothesis and are labeled as such, not as structure-prediction performance",
 "endpoints":[
  ep('EP_AAR',{"mean":vals['aar'],"std":d['metrics']['aar']['std'],"n":75,"scope":"Tier A 75-complex subset, fixed-backbone arm"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_CAAR',{"mean":vals['caar'],"std":d['metrics']['caar']['std'],"n":75,"scope":"Tier A fixed-backbone arm"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_RMSD',{"mean":vals['rmsd'],"std":0.0,"n":75,"scope":"fixed_backbone: 0.0 by construction","interpretation":"structural metric not a prediction under this hypothesis"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_FNAT',{"mean":vals['fnat'],"std":d['metrics']['fnat']['std'],"n":75,"scope":"fixed_backbone arm"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_DOCKQ',{"mean":vals['dockq'],"std":d['metrics']['dockq']['std'],"n":75,"scope":"fixed_backbone arm"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_EPIF1',{"mean":vals['epitope_f1'],"std":0.0,"n":75,"scope":"fixed_backbone arm"},'runs_w2/eval_v2/evaluation_metrics.json'),
  ep('EP_BENCH_CMP',{"comparison":"deferred to packaging (benchmark_comparison.csv) with fixed-backbone caveat labels"},'runs_w2/eval_v2/evaluation_metrics.json')]}
json.dump(ev3, open(L('runs_w2/eval_v2/w2s3_evidence.json'),'w'), indent=2)
print('evidence files written')
