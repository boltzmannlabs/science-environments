#!/usr/bin/env python3
"""Create benchmark comparison.md and figures from the measured run (no invented values)."""
import csv, json, os
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RES=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
BENCH='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_020_flab_antibody_developability_ranking'
os.makedirs(BENCH+'/figures',exist_ok=True)
metrics={r['metric']:r for r in csv.DictReader(open(RES+'/metrics.csv')) if r['method']=='G1_progen2_small'}
g2={r['metric']:r for r in csv.DictReader(open(RES+'/metrics.csv')) if r['method']=='G2_esm2_150m'}
ref={'pearson_r':0.5616031881352544,'spearman_rho':0.44928031569009264,'kendall_tau_b':0.30744769422800594}
def pos(r): return float(r['value_sign_inverted_for_paper_comparison'])
lines=['# Calculated comparison: VEGF / G6.31 expression ranking','',
'Run: `run_001_subagent_20261129T105945Z`. Comparator: published FLAb Koenig G6 Exp. ProGen2-Small row (reference.md; pinned corr CSV). All values below are favorable-positive convention, i.e. the negative of raw signed corr(mean perplexity, fitness); raw signed values remain in metrics.csv.',
'',
'| Model / metric | Pearson r | Spearman rho | Kendall tau-b | Scope |',
'|---|---:|---:|---:|---|',
'| Published ProGen2-Small | %.5f | %.5f | %.5f | paper reference |'%(ref['pearson_r'],ref['spearman_rho'],ref['kendall_tau_b']),
'| Our ProGen2-Small (G1) | %.5f | %.5f | %.5f | 4,275 matched rows, zero-shot |'%(pos(metrics['pearson_r']),pos(metrics['spearman_rho']),pos(metrics['kendall_tau_b'])),
'| Our ESM-2 150M (G2) | %.5f | %.5f | %.5f | 4,275 matched rows; no published Koenig G6 row |'%(pos(g2['pearson_r']),pos(g2['spearman_rho']),pos(g2['kendall_tau_b'])),
'',
'95%% paired-row bootstrap intervals (500 resamples, seed 20261129), favorable-positive orientation: G1 Pearson %.5f-%.5f; G2 Pearson %.5f-%.5f. Full intervals in metrics.csv.'%(
 float(metrics['pearson_r_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[0]),float(metrics['pearson_r_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[1]),
 float(g2['pearson_r_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[0]),float(g2['pearson_r_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[1])),
'',
'Interpretation: the G1 reproduction is a genuine negative relative to the published ProGen2-Small Pearson (0.318 vs 0.562); rank agreement is closer (0.386 vs 0.449; tau 0.264 vs 0.307). Deviations: public HF checkpoint and transformers runtime adaptation; chain treatment and perplexity equation were matched to the pinned source. G2 is independent evidence for the panel, not a published-benchmark win. Expression enrichment only; no binding/yield claim.',
'',
'![Results comparison](figures/results_comparison.png)',
'',
'Figure: favorable-positive correlations for the published ProGen2-Small reference and the two zero-shot arms. Error bars show 95% paired bootstrap intervals for newly calculated values; the published row has no uncertainty estimate in the reference.',
'',
'![Workflow results](figures/workflow_results.png)',
'',
'Figure: frozen scoring workflow — label-free paired sequences → G1/G2 shards → ranking freeze → single evaluator-only label join → signed metrics and comparison.']
open(BENCH+'/comparison.md','w').write('\n'.join(lines)+'\n')
# matplotlib figures
try:
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 import numpy as np
 labels=['Pearson r','Spearman rho','Kendall tau-b']; x=np.arange(3); w=0.25
 pub=[ref[k] for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 g1=[pos(metrics[k]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 g2v=[pos(g2[k]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 lo1=[float(metrics[k+'_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[0]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 hi1=[float(metrics[k+'_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[1]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 lo2=[float(g2[k+'_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[0]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 hi2=[float(g2[k+'_bootstrap_ci95_raw']['value_sign_inverted_for_paper_comparison'].split('..')[1]) for k in ['pearson_r','spearman_rho','kendall_tau_b']]
 fig,ax=plt.subplots(figsize=(8,4.5))
 ax.bar(x-w,pub,w,label='Published ProGen2-Small',color='#888888')
 b1=ax.bar(x,g1,w,label='Our ProGen2-Small (G1)',color='#1f77b4'); ax.errorbar(x,g1,[np.array(g1)-np.array(lo1),np.array(hi1)-np.array(g1)],fmt='none',ecolor='black',capsize=3)
 b2=ax.bar(x+w,g2v,w,label='Our ESM-2 150M (G2)',color='#ff7f0e'); ax.errorbar(x+w,g2v,[np.array(g2v)-np.array(lo2),np.array(hi2)-np.array(g2v)],fmt='none',ecolor='black',capsize=3)
 ax.set_xticks(x);ax.set_xticklabels(labels);ax.set_ylabel('favorable-positive correlation');ax.set_ylim(0,0.65);ax.legend(fontsize=8);ax.set_title('Koenig G6 expression: measured vs published');fig.tight_layout();fig.savefig(BENCH+'/figures/results_comparison.png',dpi=140)
 fig2,ax2=plt.subplots(figsize=(9,3.2));ax2.axis('off')
 stages=[('Frozen panel\n4,275 pairs','label-free'),('G1 / G2 shards\n9 x 500/275','perplexity'),('Rank freeze\n13:51:22Z','no label read'),('Label join\nonce','evaluator only'),('Signed metrics\n+ bootstrap','4,275 matched')]
 for i,(txt,sub) in enumerate(stages):
  ax2.text(i,0.6,txt,ha='center',va='center',fontsize=9,bbox=dict(boxstyle='round,pad=0.4',fc='#eef4fa',ec='#336699'))
  ax2.text(i,0.18,sub,ha='center',va='center',fontsize=7,color='#555555')
  if i<len(stages)-1: ax2.annotate('',xy=(i+0.72,0.6),xytext=(i+0.28,0.6),arrowprops=dict(arrowstyle='->',color='black'))
 ax2.set_xlim(-0.6,len(stages)-0.4);fig2.tight_layout();fig2.savefig(BENCH+'/figures/workflow_results.png',dpi=140)
 print('figures written')
except Exception as e:
 print('matplotlib unavailable:',type(e).__name__,str(e)[:200])
print('comparison written')