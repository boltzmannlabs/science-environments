import shutil, hashlib, os, subprocess, json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Mirror genuine deliverables to ledger-declared alias path (byte-identical)
alias=ROOT+'/il36r_results'; os.makedirs(alias,exist_ok=True)
for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']:
    src=ROOT+'/results/il36r_results/'+d; dst=alias+'/'+d
    shutil.copyfile(src,dst); assert sha(src)==sha(dst)
print('aliased 5 deliverables (byte-identical)')
# Validate PACKAGE stage with canonical evidence (declared outputs under results/)
plan=json.load(open(ROOT+'/research/plan.json')); ep4=next(e for e in plan['endpoints'] if e['id']=='E4_candidate_selection')
ev={'outcome':'success','summary':'Five required deliverables packaged at results/il36r_results/ (ENVIRONMENT_SPEC.md contract) with byte-identical mirrors at ledger-declared il36r_results/; result manifest frozen before independent review; Boltz2 branch retained as blocked external queue.',
 'artifacts':[{'path':'results/il36r_results/'+d,'sha256':sha(ROOT+'/results/il36r_results/'+d)} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]+[{'path':'research/result_manifest_frozen.json','sha256':sha(ROOT+'/research/result_manifest_frozen.json')}],
 'endpoints':[{'id':'E4_candidate_selection','status':'computed','value':'13-member ranked panel; 12 distinct candidates + native control','definition':ep4['definition'],'control_id':ep4['control_id'],'evidence_path':'results/il36r_results/shortlist.csv'}]}
open(ROOT+'/research/PACKAGE_evidence.json','w').write(json.dumps(ev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'validate','--stage','PACKAGE','--evidence','research/PACKAGE_evidence.json'],capture_output=True,text=True)
print('validate PACKAGE',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',ROOT,'status'],capture_output=True,text=True)
d=json.loads(r.stdout); print('complete',d['completion']['complete'],'reasons',d['completion']['reasons'][:10])
