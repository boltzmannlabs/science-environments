import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
old=json.load(open(R+'/execution/plan.json'))
outmap={
 'r-s0-intake':['runs/s8_fullatom_candidates/intake_verification.json'],
 'r-s1-injection':['src/injected/injection_gate.json'],
 'r-s2-fold':['runs/s8_fullatom_candidates/fold.log'],
 'r-s2-codesign':['runs/s10_codesign/out/summary.json'],
 'r-s3-identity':['runs/s8_fullatom_candidates/identity_gate.json'],
 'r-s4-endpoints':['runs/s9_eval/metrics.json','runs/s9_eval/endpoint_definitions.json'],
 'r-s5-package':['lcat_results/report_recovery.md','lcat_results/benchmark_comparison_recovery.csv','review_manifest_v2.sha256']}
rep2=json.load(open(R+'/execution/replacement_s2_codesign.json'))
order=['r-s0-intake','r-s1-injection','r-s2-fold','r-s2-codesign','r-s3-identity','r-s4-endpoints','r-s5-package']
specs={s['id']:s for s in old['stages']}; specs['r-s2-codesign']=rep2
stages=[]
for sid in order:
    s=specs[sid]
    stages.append({'id':sid+'-v2','kind':'manual','operation':s['operation'],
      'tool':s.get('tool','reconciled-evidence'),'version':str(s.get('version',''))+' (reconciled v2; no science rerun)',
      'workflow':s.get('workflow',old.get('workflow_id','WF4-A-recovery')),
      'inputs':[{'path':p} for p in outmap[sid]],
      'outputs':[{'path':p} for p in outmap[sid]],
      'parameters':dict(s.get('parameters',{})),
      'depends_on':[d+'-v2' for d in order[:order.index(sid)]]})
plan={'workflow_id':'WF4-A-recovery + WF4-B (reconciled v2)','endpoints':old['endpoints'],'stages':stages,
      'note':'Reconciled plan: all stages already executed; evidence files are the unchanged on-disk artifacts. No rerun.'}
json.dump(plan,open(R+'/execution/plan_final.json','w'),indent=1)
print('stages',len(stages))
