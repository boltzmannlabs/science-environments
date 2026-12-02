import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
manifest={
 'task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
 'validated_at':'after BUNDLE_canonical validation 2026-11-28',
 'plan_sha256':'6b3c9b125bb57aeb94c52f0cb46e12506a10692cc55954e48eb71288422fc64a',
 'results_sha256':None,
 'canonical_outputs':[{'path':root+'/tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f)} for f in files],
 'supporting':[{'path':root+'/raw/scrmsd.json','sha256':sha(root+'/raw/scrmsd.json')},
               {'path':root+'/raw/hcdr3_only_aar_manual.json','sha256':sha(root+'/raw/hcdr3_only_aar_manual.json')},
               {'path':root+'/raw/hcdr123_aar_manual.json','sha256':sha(root+'/raw/hcdr123_aar_manual.json')},
               {'path':root+'/raw/af2_jobs.json','sha256':sha(root+'/raw/af2_jobs.json')},
               {'path':root+'/STAGE_MANIFEST.md','sha256':sha(root+'/STAGE_MANIFEST.md')}],
 'known_limitations':['released ABB2/ABB3/ABB3-LM/ESMFold scRMSD not reproduced (context only)',
   'own AF2-multimer protocol not absolutely comparable to released values',
   'fp16 inference; only cached checkpoint named acvr2b_holdout',
   'one AF2 submission relabelled hcdr3_only_rank3_replicate from actual sequence identity',
   'computational recovery/scRMSD do not establish experimental affinity/activity']}
p=root+'/research/final_review_manifest.json'; write_file(p,json.dumps(manifest,indent=2)+'\n'); print('manifest',sha(p))
