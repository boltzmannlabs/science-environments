import json, hashlib, subprocess, os, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
plan=json.load(open(PHASE+'/research/plan.json')); ep4=next(e for e in plan['endpoints'] if e['id']=='E4_selection')
manifest={'phase':'alternatives_20261128T170632Z','task_id':'task_015_il36r_igdesign_cdr_redesign',
 'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),'before_final_review':True,
 'bundle_dir':'results/il36r_results','deliverables':{d:{'path':'results/il36r_results/'+d,'sha256':sha(OUT+'/'+d)} for d in ds},
 'key_evidence':{'calculator_checks':sha(PHASE+'/research/calculator_checks.json'),'abb2':sha(OUT+'/raw/abb2_alt_scrmsd.json'),'abb3':sha(OUT+'/raw/abb3_alt_scrmsd.json'),'panel':sha(OUT+'/raw/alt_panel.json')},
 'workflow_ids':['DESIGN_A','DESIGN_B','DESIGN_C','EVAL_ABB2','EVAL_ABB3'],'native_gates':{'ABB2':'PASS','ABB3':'PASS'},
 'traceability_deviation':'EVAL_ABB2 evidence hash superseded by deterministic re-score; values unchanged'}
p=PHASE+'/research/result_manifest.json'; open(p,'w').write(json.dumps(manifest,indent=2)+'\n')
ev={'outcome':'success','summary':'New-phase five-file bundle packaged with explicit lineage; prior bundle untouched; ABB2/ABB3 native gates PASS; honest negative retained.',
 'artifacts':[{'path':'results/il36r_results/'+d,'sha256':sha(OUT+'/'+d)} for d in ds]+[{'path':'research/result_manifest.json','sha256':sha(p)}],
 'endpoints':[{'id':'E4_selection','status':'computed','value':'22 distinct candidates + native; 3 distinct design workflows','definition':ep4['definition'],'control_id':ep4['control_id'],'evidence_path':'results/il36r_results/shortlist.csv'}]}
open(PHASE+'/research/ev_PACKAGE_ALT.json','w').write(json.dumps(ev,indent=2))
print('PACKAGE_ALT',run(['validate','--stage','PACKAGE_ALT','--evidence','research/ev_PACKAGE_ALT.json']))
r=run(['check-complete']); print('check-complete',r)
