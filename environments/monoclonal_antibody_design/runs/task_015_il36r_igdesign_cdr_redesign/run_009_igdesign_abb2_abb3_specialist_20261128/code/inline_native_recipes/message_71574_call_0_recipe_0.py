import json, subprocess, sqlite3, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='PACKAGE'").fetchone()[0])
new=dict(spec); new['id']='PACKAGE_R1'
# outputs at registered required_outputs paths (byte-identical mirrors already exist)
new['outputs']=[{'path':'il36r_results/'+d} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]
new['inputs']=[{'path':'research/result_manifest_frozen.json','sha256':sha(ROOT+'/research/result_manifest_frozen.json')},
               {'path':'results/il36r_results/abb2_scrmsd.json','sha256':sha(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json')}]
new['parameters']={'packaging':'byte-identical mirrors at registered required_outputs paths; canonical results/il36r_results/ retained','no_reexecution':True}
stg=ROOT+'/research/PACKAGE_R1_stage.json'; open(stg,'w').write(json.dumps(new,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'replace-stage','--stage','PACKAGE','--file',stg,'--reason','Traceability-only registration repair: required_outputs registered at il36r_results/...; byte-identical mirrors created there from canonical results/il36r_results/ packages. No science rerun; replacement declares registered paths as outputs.'],capture_output=True,text=True)
print('replace',r.returncode,(r.stdout+r.stderr).strip())
# validate new stage
ep4=next(e for e in json.load(open(ROOT+'/research/plan.json'))['endpoints'] if e['id']=='E4_candidate_selection')
ev={'outcome':'success','summary':'Five required deliverables present at registered paths with byte-identical canonical copies under results/il36r_results/; manifest frozen before review; Boltz2 branch blocked external queue.',
 'artifacts':[{'path':'il36r_results/'+d,'sha256':sha(ROOT+'/il36r_results/'+d)} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]+[{'path':'research/result_manifest_frozen.json','sha256':sha(ROOT+'/research/result_manifest_frozen.json')}],
 'endpoints':[{'id':'E4_candidate_selection','status':'computed','value':'13-member ranked panel; 12 distinct candidates + native control','definition':ep4['definition'],'control_id':ep4['control_id'],'evidence_path':'il36r_results/shortlist.csv'}]}
open(ROOT+'/research/PACKAGE_R1_evidence.json','w').write(json.dumps(ev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'validate','--stage','PACKAGE_R1','--evidence','research/PACKAGE_R1_evidence.json'],capture_output=True,text=True)
print('validate',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',ROOT,'status'],capture_output=True,text=True)
d=json.loads(r.stdout); print('complete',d['completion']['complete'],'reasons',d['completion']['reasons'][:8])
