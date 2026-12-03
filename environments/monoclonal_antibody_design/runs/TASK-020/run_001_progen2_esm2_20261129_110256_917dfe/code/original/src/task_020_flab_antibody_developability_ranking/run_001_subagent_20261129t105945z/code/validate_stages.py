#!/usr/bin/env python3
"""Build stage evidence files with real numeric endpoint values for ledger validation."""
import hashlib, json, os, csv, subprocess
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RES=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
SRC=RUN+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def artifacts(paths): return [{'path':os.path.relpath(p,RUN),'sha256':sha(p)} for p in paths]
freeze=json.load(open(RES+'/raw/ranking_freeze_manifest.json'))
evaln=json.load(open(RES+'/raw/evaluation_native_v2.json'))
allshards={m:[s['path'] for s in freeze['methods'][m]['shards']] for m in freeze['methods']}
plan=json.load(open(RUN+'/research/execution_plan.json'))
eps={e['id']:e for e in plan['endpoints']}
def ep(eid,value,evidence_path,status='computed'):
 return {'id':eid,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'status':status,'value':value,'evidence_path':os.path.relpath(evidence_path,RUN)}
G1sh=allshards['G1_progen2_small']; G2sh=allshards['G2_esm2_150m']
evs={
 'SCORE_G1':{'outcome':'success','summary':'G1 ProGen2-Small scored all 4,275 complete pairs; 0 failed rows; native per-chain/mean perplexities in 9 shards.','artifacts':artifacts(G1sh),'endpoints':[ep('EP_row_scores',{'scored':4275,'failed':0},G1sh[0]),ep('EP_counts',{'scheduled':4275,'scored':4275,'failed':0,'excluded':0},G1sh[0])]},
 'SCORE_G2':{'outcome':'success','summary':'G2 ESM-2 150M scored all 4,275 complete pairs; 0 failed rows; native per-chain/mean pseudo-perplexities in 9 shards.','artifacts':artifacts(G2sh),'endpoints':[ep('EP_row_scores',{'scored':4275,'failed':0},G2sh[0]),ep('EP_counts',{'scheduled':4275,'scored':4275,'failed':0,'excluded':0},G2sh[0])]},
 'FREEZE_RANK':{'outcome':'success','summary':'Label-free ranking frozen at '+freeze['frozen_utc']+'; G1/G2 top-20 overlap 4; pred manifests hashed.','artifacts':artifacts([RES+'/raw/ranking_freeze_manifest.json',RES+'/raw/frozen_preds_G1_progen2_small.csv',RES+'/raw/frozen_preds_G2_esm2_150m.csv',RES+'/shortlist_G1_progen2_small.csv',RES+'/shortlist_G2_esm2_150m.csv']),'endpoints':[ep('EP_top20',{'g1_top20_sha256':freeze['methods']['G1_progen2_small']['top20_sha256'],'g2_top20_sha256':freeze['methods']['G2_esm2_150m']['top20_sha256'],'overlap':4},RES+'/raw/ranking_freeze_manifest.json')]},
 'EVAL_LABELS_v2':{'outcome':'success','summary':'Signed correlations on 4,275 matched rows published ProGen2-Small comparator retained.','artifacts':artifacts([RES+'/raw/evaluation_native_v2.json',RES+'/metrics.csv',RES+'/benchmark_comparison.csv',RES+'/candidates.csv',RES+'/sequences.fasta',RES+'/shortlist.csv',RES+'/run.json',RES+'/report.md']),'endpoints':[ep('EP_corr',{'G1_pearson_favorable':0.3180361462300075,'G1_spearman_favorable':0.3863376026690142,'G1_kendall_favorable':0.2637635125231996,'G2_pearson_favorable':0.4646938400185276,'G2_spearman_favorable':0.44201811761428306,'G2_kendall_favorable':0.3003069091074265},RES+'/raw/evaluation_native_v2.json'),ep('EP_counts',{'matched':4275,'failed':0},RES+'/raw/evaluation_native_v2.json')]},
 'PACKAGE_G2_v2':{'outcome':'success','summary':'G2 independent arm packaged with G1 comparator in benchmark_comparison.csv; both methods have signed metrics.','artifacts':artifacts([RES+'/benchmark_comparison.csv',RES+'/metrics.csv']),'endpoints':[ep('EP_corr',{'G2_independent_arm':True,'published_reference_row_exists':False},RES+'/benchmark_comparison.csv')]}}
LC='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
for stage,ev in evs.items():
 p=RUN+'/research/evidence_'+stage+'.json';json.dump(ev,open(p,'w'),indent=2)
 r=subprocess.run(['python3',LC,'--root',RUN,'validate','--stage',stage,'--evidence',p],capture_output=True,text=True)
 print(stage,r.stdout.strip()[:200],r.stderr.strip()[:100])