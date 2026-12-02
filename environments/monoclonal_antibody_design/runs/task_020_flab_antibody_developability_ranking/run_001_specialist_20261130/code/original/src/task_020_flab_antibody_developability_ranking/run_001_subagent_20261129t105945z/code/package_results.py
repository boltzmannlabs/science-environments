#!/usr/bin/env python3
"""Build run.json, saved_artifacts.csv, run_files.csv, tool_details.json and observable events."""
import hashlib, json, os, csv
from datetime import datetime, timezone
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
SRC=RUN+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RES=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(65536),b''): h.update(b)
 return h.hexdigest()
def rel(p): return os.path.relpath(p,RUN)
evaln=json.load(open(RES+'/raw/evaluation_native.json'))
freeze=json.load(open(RES+'/raw/ranking_freeze_manifest.json'))
paths={
 'run.json':None,'report.md':RES+'/report.md','candidates.csv':RES+'/candidates.csv','shortlist.csv':RES+'/shortlist.csv',
 'sequences.fasta':RES+'/sequences.fasta','metrics.csv':RES+'/metrics.csv','benchmark_comparison.csv':RES+'/benchmark_comparison.csv',
 'ranking_freeze_manifest.json':RES+'/raw/ranking_freeze_manifest.json','evaluation_native.json':RES+'/raw/evaluation_native.json',
 'method_freeze.json':SRC+'/code/method_freeze.json','score_panel.py':SRC+'/code/score_panel.py',
 'panel_unlabeled.csv':SRC+'/inputs/scoring_panel/panel_unlabeled.csv','labels_restricted.csv':SRC+'/inputs/evaluation_labels/labels_restricted.csv'}
records=[
 {'id':'C01','tool':'score_panel.py','source':'open-source FLAb pinned protocol; public HF weights','inputs':{'panel':rel(paths['panel_unlabeled.csv']),'weights_G1':rel(RUN+'/weights/progen2-small/model.safetensors'),'weights_G2':rel(RUN+'/weights/esm2_t30_150M_UR50D/model.safetensors')},'parameters':{'methods':['G1_progen2_small','G2_esm2_150m'],'shards':9,'seed':42,'chain':'separate_average'},'outputs':{'shards':'results/.../raw/scores_*.csv'}},
 {'id':'C02','tool':'freeze_ranks.py','source':'MAIN code','inputs':{'scores':'@raw/scores_*.csv'},'parameters':{'rule':'20 lowest mean_ppl, tie by source_row'},'outputs':{'manifest':'@raw/ranking_freeze_manifest.json'}},
 {'id':'C03','tool':'evaluate.py','source':'MAIN scipy.stats calculator','inputs':{'labels':'@src/inputs/evaluation_labels/labels_restricted.csv','frozen':'@raw/ranking_freeze_manifest.json'},'parameters':{'pearson':'pearsonr','spearman':'spearmanr','kendall':'kendalltau(variant=b)','bootstrap':500,'seed':20261129},'outputs':{'native':'@raw/evaluation_native.json'}}]
run={
 'task_id':'task_020_flab_antibody_developability_ranking','run_id':'run_001_subagent_20261129T105945Z','workflow_id':'G1_progen2_small+G2_esm2_150m',
 'created_utc':datetime.now(timezone.utc).isoformat(),'state':'scientific_complete_pending_independent_review',
 'paths':{'src':'src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z','results':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'},
 'inputs':{'task_file':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_020_flab_antibody_developability_ranking.md','task_sha256':'395545bc04384817d8bf8e719d96443e31e5fd3bfe7ba12af691b79b7691b517','benchmark_file':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_020_flab_antibody_developability_ranking/reference.md','benchmark_sha256':'669070085bf802bc88cd3e3b859bcf0de6e6e1816a2dbd7684eb5f6522cbd7b2','source_csv_sha256':'7ec320e663f01f1bfeee9c62eb2520d602a11e3cf12d8ca93a714e89ccb48e4b','scoring_panel_sha256':sha(paths['panel_unlabeled.csv']),'evaluation_labels_sha256':sha(paths['labels_restricted.csv'])},
 'preparation':{'rows':4275,'complete_pairs':4275,'unique_pairs':4275,'metadata_discrepancy':'source metadata 4276 vs verified actual 4275','label_policy':'evaluator-only; joined once after frozen rankings; exposure disclosed in report.md','freeze_utc':freeze['frozen_utc']},
 'records':records,'by_record':{'C01':{'G1_weights_sha256':sha(RUN+'/weights/progen2-small/model.safetensors'),'G2_weights_sha256':sha(RUN+'/weights/esm2_t30_150M_UR50D/model.safetensors')}},
 'stages':[
  {'id':'RESEARCH','result':'antibody-specialist-v2 -> coordinator -> 5 leaves; 50 findings dispositioned'},
  {'id':'SCORE_G1','result':'4275/4275 scored, 0 failed','evidence':freeze['methods']['G1_progen2_small']},
  {'id':'SCORE_G2','result':'4275/4275 scored, 0 failed','evidence':freeze['methods']['G2_esm2_150m']},
  {'id':'FREEZE_RANK','result':'frozen before label join; top20 overlap 4','evidence':{'sha256':sha(RES+'/raw/ranking_freeze_manifest.json')}},
  {'id':'EVAL_LABELS','result':'signed correlations with CIs; published comparator recorded','evidence':{'sha256':sha(RES+'/raw/evaluation_native.json'),'metrics':[{'method':x['method'],'metric':x['metric'],'value':x['value']} for x in evaln['metrics'] if not x['metric'].endswith('ci95_raw')]}}],
 'outcome':{'primary_G1_favorable_orientation':{'pearson':0.3180361462300075,'spearman':0.3863376026690142,'kendall':0.2637635125231996},'published_reference':{'pearson':0.5616031881352544,'spearman':0.44928031569009264,'kendall':0.30744769422800594},'interpretation':'real shortfall vs published ProGen2-Small; G2 independent arm has no published Koenig G6 reference'},
 'artifacts':{k:{'path':rel(v),'sha256':sha(v)} for k,v in paths.items() if k!='run.json' and v},
 'deviations':['Public HF checkpoint replaces unavailable FLAb-documented local checkpoint path; chain/perplexity protocol matched.','Pinned upstream ProGen2 adapter syntax defect and transformers runtime incompatibility required MAIN-local compatibility fixes; failed attempts retained.']}
p=RES+'/run.json'
json.dump(run,open(p,'w'),indent=2)
print('run.json',sha(p))
# source-side saved_artifacts.csv
inv=[]
for name,path in [('workflow.md',SRC+'/workflow.md'),('run.yaml',SRC+'/run.yaml'),('score_panel.py',SRC+'/code/score_panel.py'),('method_freeze.json',SRC+'/code/method_freeze.json'),('panel_unlabeled.csv',paths['panel_unlabeled.csv']),('labels_restricted.csv',paths['labels_restricted.csv']),('run.json',p),('report.md',paths['report.md']),('metrics.csv',paths['metrics.csv']),('candidates.csv',paths['candidates.csv']),('shortlist.csv',paths['shortlist.csv']),('sequences.fasta',paths['sequences.fasta']),('benchmark_comparison.csv',paths['benchmark_comparison.csv'])]:
 inv.append({'name':name,'path':rel(path),'role':'source/results artifact','bytes':os.path.getsize(path),'sha256':sha(path)})
with open(SRC+'/inputs/saved_artifacts.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['name','path','role','bytes','sha256']);w.writeheader();w.writerows(inv)
with open(SRC+'/inputs/execution_records/run_files.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['name','path','role','bytes','sha256']);w.writeheader();w.writerows(inv)
json.dump({'records':records,'by_record':run['by_record']},open(SRC+'/inputs/execution_records/tool_details.json','w'),indent=2)
events=[{'utc':freeze['frozen_utc'],'event':'ranking_frozen_label_free'},{'utc':evaln['computed_utc'],'event':'labels_joined_once_after_freeze'},{'utc':datetime.now(timezone.utc).isoformat(),'event':'bundle_packaged'}]
with open(SRC+'/inputs/execution_records/observable_events.jsonl','w') as f:
 for e in events: f.write(json.dumps(e)+'\n')
print('packaged',len(inv),'inventory rows')