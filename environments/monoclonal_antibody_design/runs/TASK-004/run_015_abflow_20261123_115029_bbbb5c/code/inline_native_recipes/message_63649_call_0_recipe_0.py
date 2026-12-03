import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
plan=json.load(open(R+'/execution/plan.json'))
outmap={
 'r-s0-intake':['runs/s8_fullatom_candidates/intake_verification.json'],
 'r-s1-injection':['src/injected/injection_gate.json'],
 'r-s2-fold':['runs/s8_fullatom_candidates/fold.log'],
 'r-s2-codesign':['runs/s10_codesign/out/summary.json'],
 'r-s3-identity':['runs/s8_fullatom_candidates/identity_gate.json'],
 'r-s4-endpoints':['runs/s9_eval/metrics.json','runs/s9_eval/endpoint_definitions.json'],
 'r-s5-package':['lcat_results/report_recovery.md','lcat_results/benchmark_comparison_recovery.csv','review_manifest_v2.sha256']}
rep2=json.load(open(R+'/execution/replacement_s2_codesign.json'))
stages=list(plan['stages'])+[rep2]
newst=[]
for s in stages:
    t=dict(s); t['id']=s['id']+'-v2'; t['version']=str(s.get('version',''))+' (reconciled v2; no science rerun)'
    t['outputs']=[{'path':p} for p in outmap[s['id']]]
    if s.get('kind')=='remote': t['kind']='manual'
    newst.append(t)
for t in newst:
    t['depends_on']=[d+'-v2' if d in [s['id'] for s in stages] else d for d in t['depends_on']]
plan['stages']=newst
json.dump(plan,open(R+'/execution/plan_final.json','w'),indent=1)
print([s['id'] for s in newst])
