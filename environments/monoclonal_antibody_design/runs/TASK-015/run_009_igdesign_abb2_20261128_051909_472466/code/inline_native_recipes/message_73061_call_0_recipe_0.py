import json, hashlib, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
# invalidate PACKAGE_ALT_R1 (traceability only), then replace with canonical outputs + archive flag
print('invalidate',run(['invalidate','--stage','PACKAGE_ALT_R1','--reason','Traceability-only: completion check needs canonical deliverable paths as active evidence; versioned copies already verified byte-identical.']))
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
s=json.loads(c.execute("select spec from stages where id='PACKAGE_ALT_R1'").fetchone()[0])
ns=dict(s); ns['id']='PACKAGE_ALT_R2'
ns['outputs']=[{'path':'results/il36r_results/'+d} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]
ns['parameters']=dict(s['parameters']); ns['parameters']['repair']='canonical-path registration for completion check; byte-identical outputs'
p=PHASE+'/research/replace_PACKAGE_ALT_R2.json'; open(p,'w').write(json.dumps(ns,indent=2))
print('replace',run(['replace-stage','--stage','PACKAGE_ALT_R1','--file',p,'--archive-overwritten-output','--reason','Register canonical deliverable paths as active evidence; byte-identical outputs preserved and archived by runtime; no science rerun.']))
plan=json.load(open(PHASE+'/research/plan.json')); ep4=next(e for e in plan['endpoints'] if e['id']=='E4_selection')
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
ev={'outcome':'success','summary':'Five new-phase deliverables at canonical paths with verified hashes; versioned byte-identical copies retained; lineage to prior bundle.',
 'artifacts':[{'path':'results/il36r_results/'+d,'sha256':sha(OUT+'/'+d)} for d in ds]+[{'path':'results/il36r_results/package_v1/'+d,'sha256':sha(OUT+'/package_v1/'+d)} for d in ds]+[{'path':'research/result_manifest.json','sha256':sha(PHASE+'/research/result_manifest.json')}],
 'endpoints':[{'id':'E4_selection','status':'computed','value':'22 distinct candidates + native; 3 design workflows','definition':ep4['definition'],'control_id':ep4['control_id'],'evidence_path':'results/il36r_results/shortlist.csv'}]}
open(PHASE+'/research/ev_PACKAGE_ALT_R2.json','w').write(json.dumps(ev,indent=2))
print('validate',run(['validate','--stage','PACKAGE_ALT_R2','--evidence','research/ev_PACKAGE_ALT_R2.json']))
print('check-complete',run(['check-complete']))
