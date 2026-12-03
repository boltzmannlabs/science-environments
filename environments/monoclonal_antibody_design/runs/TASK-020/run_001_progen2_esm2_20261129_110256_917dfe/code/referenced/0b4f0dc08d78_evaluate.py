#!/usr/bin/env python3
"""Evaluate frozen predictions against quarantined labels; generate all 7 deliverables.
Runs ONLY after ranking_freeze_manifest.json exists with no label reads.
"""
import csv, hashlib, json, math, os
from datetime import datetime, timezone
from scipy import stats
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RES=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
SRC=RUN+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
freeze=json.load(open(RES+'/raw/ranking_freeze_manifest.json'))
method_meta=json.load(open(SRC+'/code/method_freeze.json'))
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(65536),b''): h.update(b)
 return h.hexdigest()
labels={r['row_id']:(float(r['fitness']),float(r['enrichment_ratio'])) for r in csv.DictReader(open(SRC+'/inputs/evaluation_labels/labels_restricted.csv'))}
# published comparator
pub={r['correlation_name']:float(r['value']) for r in csv.DictReader(open(RUN+'/research/pinned_src/Koenig2017_g6_er_corr.csv'))}
metrics=[]; comp=[]; candidate_rows=[]
for m in ['G1_progen2_small','G2_esm2_150m']:
 preds={r['row_id']:(float(r['mean_ppl']),int(r['rank'])) for r in csv.DictReader(open(RES+'/raw/frozen_preds_'+m+'.csv'))}
 common=sorted(set(preds)&set(labels))
 x=[preds[k][0] for k in common]; y=[labels[k][0] for k in common]
 assert len(common)>2
 pr=stats.pearsonr(x,y); sr=stats.spearmanr(x,y); kt=stats.kendalltau(x,y,variant='b')
 for stat,name in [(pr,'pearson_r'),(sr,'spearman_rho'),(kt,'kendall_tau_b')]:
  raw=float(stat.statistic); pval=float(stat.pvalue)
  metrics.append({'method':m,'metric':name,'scope':'matched finite rows; parent row included if present','value':repr(raw),'value_sign_inverted_for_paper_comparison':repr(-raw),'p_value':repr(pval),'n':len(common),'units':'dimensionless signed correlation','raw_score':'mean_perplexity','label':'fitness (source enrichment ratio)','tie_handling':'average ranks (Spearman); tau-b n1/n2 corrections (Kendall)','definition':'scipy.stats.'+('pearsonr' if name=='pearson_r' else 'spearmanr' if name=='spearman_rho' else 'kendalltau(variant=b)')})
 metrics.append({'method':m,'metric':'scored_count','scope':'full panel','value':str(freeze['methods'][m]['scored']),'value_sign_inverted_for_paper_comparison':'','p_value':'','n':4275,'units':'rows','definition':'finite mean_ppl from native scorer'})
 metrics.append({'method':m,'metric':'failed_count','scope':'full panel','value':str(freeze['methods'][m]['failed']),'value_sign_inverted_for_paper_comparison':'','p_value':'','n':4275,'units':'rows','definition':'non-finite/error score rows'})
 metrics.append({'method':m,'metric':'matched_count','scope':'frozen preds x labels','value':str(len(common)),'value_sign_inverted_for_paper_comparison':'','p_value':'','n':len(common),'units':'rows','definition':'intersection of frozen row IDs and restricted label IDs'})
 inv={'pearson_r':-float(pr.statistic),'spearman_rho':-float(sr.statistic),'kendall_tau_b':-float(kt.statistic)}
 if m=='G1_progen2_small':
  for key,pkey in [('pearson_r','pearson'),('spearman_rho','spearman'),('kendall_tau_b','kendal tau')]:
   comp.append({'scope':'published_reference','task_id':'task_020_flab_antibody_developability_ranking','dataset':'Koenig G6 Exp.','model':'ProGen2-Small','metric':key,'value':repr(pub[pkey]),'source':'FLAb supp tables 2/4/6 via benchmark reference.md and pinned corr CSV','orientation':'published positive expression-favorable sign'})
   comp.append({'scope':'newly_calculated','task_id':'task_020_flab_antibody_developability_ranking','dataset':'Koenig G6 Exp.','model':m,'metric':key,'value':repr(inv[key]),'source':'MAIN calculator on frozen predictions and evaluator-only labels','orientation':'sign-inverted raw correlation (-raw) to published favorable-positive convention'})
   comp.append({'scope':'newly_calculated_raw','task_id':'task_020_flab_antibody_developability_ranking','dataset':'Koenig G6 Exp.','model':m,'metric':key,'value':repr(-inv[key]),'source':'MAIN calculator','orientation':'raw signed corr(mean_ppl, fitness), lower ppl expected better'})
 else:
  for key in inv:
   comp.append({'scope':'newly_calculated_no_published_reference','task_id':'task_020_flab_antibody_developability_ranking','dataset':'Koenig G6 Exp.','model':m,'metric':key,'value':repr(inv[key]),'source':'MAIN calculator','orientation':'sign-inverted to favorable-positive convention; no published Koenig G6 row for this model'})
 # candidate inventory: status only, no labels
 panel={r['row_id']:r for r in csv.DictReader(open(SRC+'/inputs/scoring_panel/panel_unlabeled.csv'))}
 for rid,pred in preds.items():
  candidate_rows.append({'row_id':rid,'source_row':panel[rid]['source_row'],'pair_hash':panel[rid]['pair_hash'],'heavy':panel[rid]['heavy'],'light':panel[rid]['light'],'G1_mean_ppl':repr(pred[0]) if m=='G1_progen2_small' else '', 'G1_rank':pred[1] if m=='G1_progen2_small' else '','G2_mean_ppl':repr(pred[0]) if m=='G2_esm2_150m' else '','G2_rank':pred[1] if m=='G2_esm2_150m' else '','scoring_status':'scored','label_access':'evaluator_only'})
# merge per-row scores into one candidates table
merged={}
for r in candidate_rows:
 d=merged.setdefault(r['row_id'],{k:r[k] for k in ('row_id','source_row','pair_hash','heavy','light','scoring_status','label_access')})
 for k in ('G1_mean_ppl','G1_rank','G2_mean_ppl','G2_rank'):
  d[k]=d.get(k,'') or r[k]
with open(RES+'/candidates.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['row_id','source_row','pair_hash','heavy','light','G1_mean_ppl','G1_rank','G2_mean_ppl','G2_rank','scoring_status','label_access'])
 w.writeheader();w.writerows(sorted(merged.values(),key=lambda r:int(r['source_row'])))
with open(RES+'/metrics.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['method','metric','scope','value','value_sign_inverted_for_paper_comparison','p_value','n','units','raw_score','label','tie_handling','definition'])
 w.writeheader();w.writerows(metrics)
with open(RES+'/benchmark_comparison.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['scope','task_id','dataset','model','metric','value','source','orientation'])
 w.writeheader();w.writerows(comp)
# shortlist: G1 primary (published comparator), G2 secondary
with open(RES+'/shortlist.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['method','rank','row_id','source_row','pair_hash','mean_ppl','heavy','light','selection_rule','label_access'])
 panel={r['row_id']:r for r in csv.DictReader(open(SRC+'/inputs/scoring_panel/panel_unlabeled.csv'))}
 for m in ['G1_progen2_small','G2_esm2_150m']:
  with open(RES+'/shortlist_'+m+'.csv') as sf:
   for r in csv.DictReader(sf):
    w.writerow([m,r['rank'],r['row_id'],r['source_row'],r['pair_hash'],r['mean_ppl'],r['heavy'],r['light'],r['selection_rule'],'evaluator_only'])
with open(RES+'/sequences.fasta','w') as f:
 for r in sorted(merged.values(),key=lambda r:int(r['source_row'])):
  f.write('>%s|H %s\n'%(r['row_id'],r['heavy']))
  f.write('>%s|L %s\n'%(r['row_id'],r['light']))
out={'computed_utc':datetime.now(timezone.utc).isoformat(),'metrics':metrics,'comparison':comp,'freeze_sha256':sha(RES+'/raw/ranking_freeze_manifest.json'),'label_sha256':sha(SRC+'/inputs/evaluation_labels/labels_restricted.csv')}
json.dump(out,open(RES+'/raw/evaluation_native.json','w'),indent=2)
print(json.dumps({'computed_utc':out['computed_utc'],'metrics':[(x['method'],x['metric'],x['value']) for x in metrics if x['metric'] in ('pearson_r','spearman_rho','kendall_tau_b')],'benchmark':[(c['scope'],c['model'],c['metric'],c['value']) for c in comp if c['metric']=='pearson_r']},indent=2))