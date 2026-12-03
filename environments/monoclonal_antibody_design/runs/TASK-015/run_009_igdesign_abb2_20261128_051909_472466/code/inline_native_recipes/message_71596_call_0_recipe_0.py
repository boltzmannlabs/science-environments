import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
m=json.load(open(ROOT+'/research/result_manifest_frozen.json'))
m['final_freeze']={'frozen_at':'2026-11-28T14:23:00Z','after_all_validation':True,'before_final_review':True,
 'alias_provenance':{'il36r_results':'relative symlink -> results/il36r_results (created after archiving byte-identical copy dir to before_alias_repair_il36r_results_20261128T140000Z)',
   'canonical_deliverable_hashes':{d:sha(ROOT+'/results/il36r_results/'+d) for d in ds},
   'archived_copy_hashes':{d:sha(ROOT+'/before_alias_repair_il36r_results_20261128T140000Z/'+d) for d in ds}},
 'ledger':{'W5_ABB2':'completed','PACKAGE_R3':'completed','W3_ANTIBMPNN':'completed','W4_ANTIBMPNN':'completed',
   'W1/W2':'completed','Boltz2':'13 accepted/unknown external-queue blocked; not resubmitted'},
 'check_complete_pending_only':['final independent review absent or stale']}
for d in ds: m['deliverables'][d]['sha256']=sha(ROOT+'/results/il36r_results/'+d)
p=ROOT+'/research/result_manifest_final.json'; open(p,'w').write(json.dumps(m,indent=2)+'\n')
print('final manifest sha',sha(p))
print('all canonical hashes match archived:',all(m['final_freeze']['alias_provenance']['canonical_deliverable_hashes'][d]==m['final_freeze']['alias_provenance']['archived_copy_hashes'][d] for d in ds))
