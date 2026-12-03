import json, hashlib, subprocess, sqlite3, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
cc=json.loads(subprocess.run(['python3',LED,'--root',ROOT,'check-complete'],capture_output=True,text=True).stdout)
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
jobs=[dict(zip(['job_id','stage','state'],r)) for r in c.execute('select job_id,stage,state from jobs')]
find=c.execute('select decision,count(*) from findings group by decision').fetchall()
comp={'task_id':'task_015_il36r_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
 'authorized_repair':'repair_20261128T134526Z/task15','verified_at':'2026-11-28T14:30:00Z',
 'check_complete':cc,'finding_dispositions':{d:n for d,n in find},
 'accepted_jobs':jobs,'native_review':{'leaf':'sa-0-4e9886d5','coordinator':'sa-0-85a1f01c','parent':'sa-0-d0217829','transport_leaf':'sa-0-86a78bd5','verdict':'accept_with_notes'},
 'verified_outputs':{d:sha(ROOT+'/results/il36r_results/'+d) for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']},
 'alias_provenance':'il36r_results -> results/il36r_results relative symlink; archived byte-identical copies in before_alias_repair_il36r_results_20261128T140000Z',
 'partial_blocked':{'Boltz2':'13 jobs accepted/unknown >7h service-pending; no metrics; not resubmitted/cancelled; UNAVAILABLE not zero'},
 'unrecoverable_blockers':[],'disposition':'Feasible qualified work complete; Boltz2 external-queue branch partial/blocked; no eligible work remains.'}
p=ROOT+'/monitor/COMPLETE_STATUS.json'; open(p,'w').write(json.dumps(comp,indent=2)+'\n')
print('wrote',p,'sha',sha(p))
print('check-complete:',cc['complete'],cc['reasons'])
