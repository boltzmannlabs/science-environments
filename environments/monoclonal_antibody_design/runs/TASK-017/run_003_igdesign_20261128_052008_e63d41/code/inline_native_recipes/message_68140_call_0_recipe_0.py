import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import subprocess
st=json.loads(subprocess.check_output(['python3',L,'--root',root,'status']))
plan_sha=st['plan_sha256']
# results_sha256 not exposed in status; read from check-complete
cc=json.loads(subprocess.check_output(['python3',L,'--root',root,'check-complete']))
m={'task_id':'task_017_tnfrsf9_igdesign_cdr_redesign','run_id':'run_001_subagent_20261128T051639Z',
   'phase':'post_correction_result_review','plan_sha256':plan_sha,'results_sha256':cc.get('results_sha256'),
   'validated_stage':'BUNDLE_canonical_final',
   'canonical_outputs':[{'path':root+'/tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f)} for f in files],
   'corrections_since_prior_review':[
     'shortlist.csv HCDR123 structural attribution remapped by actual sequence identity; hcdr123_rank1 structural value UNAVAILABLE, rank2/rank3 correctly assigned',
     'benchmark_comparison.csv gained n_semantics column clarifying n=100 is sampling pool, not one-shot count',
     'report.md structural table marks hcdr123 rank1 UNAVAILABLE and documents correction',
     'previous validated bytes archived under .execution/history/203b0d2cbe234eb68396a488447442ab/'],
   'prior_review_leaf':{'path':root+'/research/result_review_leaf_final_task17.json','sha256':sha(root+'/research/result_review_leaf_final_task17.json')},
   'known_limitations':['released predictor scRMSD reproduction unavailable','own AF2 protocol not absolutely comparable','fp16','acvr2b_holdout checkpoint','no affinity claim']}
p=root+'/research/final_review_manifest_v2.json'; write_file(p,json.dumps(m,indent=2)+'\n')
print('manifest v2 sha',sha(p),'plan',plan_sha,'results',cc.get('results_sha256'))
