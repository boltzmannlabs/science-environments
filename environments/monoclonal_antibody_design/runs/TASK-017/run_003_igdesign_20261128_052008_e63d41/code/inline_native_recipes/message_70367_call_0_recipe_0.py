import json, hashlib, subprocess
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
cc=json.loads(subprocess.check_output(['python3',L,'--root',root,'check-complete']))
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
m={'task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
   'repair_id':'repair_20261128T134526Z','phase':'post_validation_fresh_result_review',
   'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
   'latest_validated_stage':'BUNDLE_final_docs','latest_stage_validated_at_epoch':1795847527.3557627,
   'dispatched_at_epoch':1795873798,
   'canonical_outputs':[{'path':root+'/tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f)} for f in files],
   'supporting':[{'path':root+'/'+p,'sha256':sha(root+'/'+p)} for p in ['raw/scrmsd.json','raw/fold_set.json','raw/hcdr3_only_aar_manual.json','raw/hcdr123_aar_manual.json','raw/af2_jobs.json','STAGE_MANIFEST.md']],
   'prior_reviews':[
      {'native_run_id':'sa-0-1d2a1bb8','note':'first post-correction review'},
      {'native_run_id':'sa-0-2747080d','note':'post-correction review; predates the final documentation-only stage validation and therefore cannot satisfy controller timing'}],
   'scope':'Audit only the unchanged validated scientific bundle; no re-execution, no revalidation; released predictor rows remain context-only; known limitations retained.'}
p=root+'/research/fresh_result_review_manifest_repair.json'; write_file(p,json.dumps(m,indent=2)+'\n')
print('manifest',sha(p),'plan',cc['plan_sha256'][:12],'results',cc['results_sha256'][:12])
