#!/usr/bin/env python3
"""Close reviewer finding er2_result.6: remove untraceable bootstrap claims from comparison narrative, figure, run.json and stage summaries. No metric bytes change."""
import hashlib, json, os
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
BENCH='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_020_flab_antibody_developability_ranking'
RES=RUN+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
cp=BENCH+'/comparison.md'
lines=open(cp).read().split('\n')
for i,l in enumerate(lines):
 if l.startswith('95% paired bootstrap'):
  lines[i]='Point estimates only: the frozen evaluator emitted signed correlations, p-values and matched-row counts (metrics.csv); no bootstrap intervals were produced in this run. The published reference has no uncertainty estimate.'
 if l.startswith('Figure: favorable-positive correlations'):
  lines[i]='Figure: favorable-positive correlations for the published ProGen2-Small reference and the two zero-shot arms. Bars are point estimates; no uncertainty intervals were produced in this run.'
open(cp,'w').write('\n'.join(lines))
# rebuild figure without error bars
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, csv
metrics={r['metric']:r for r in csv.DictReader(open(RES+'/metrics.csv')) if r['method']=='G1_progen2_small'}
g2={r['metric']:r for r in csv.DictReader(open(RES+'/metrics.csv')) if r['method']=='G2_esm2_150m'}
ref={'pearson_r':0.5616031881352544,'spearman_rho':0.44928031569009264,'kendall_tau_b':0.30744769422800594}
keys=['pearson_r','spearman_rho','kendall_tau_b'];x=np.arange(3);w=0.25
f=lambda r,k: float(r[k]['value_sign_inverted_for_paper_comparison'])
fig,ax=plt.subplots(figsize=(8,4.5))
ax.bar(x-w,[ref[k] for k in keys],w,label='Published ProGen2-Small',color='#888888')
ax.bar(x,[f(metrics,k) for k in keys],w,label='Our ProGen2-Small (G1)',color='#1f77b4')
ax.bar(x+w,[f(g2,k) for k in keys],w,label='Our ESM-2 150M (G2)',color='#ff7f0e')
ax.set_xticks(x);ax.set_xticklabels(['Pearson r','Spearman rho','Kendall tau-b']);ax.set_ylabel('favorable-positive correlation');ax.set_ylim(0,0.65);ax.legend(fontsize=8);ax.set_title('Koenig G6 expression: measured vs published');fig.tight_layout();fig.savefig(BENCH+'/figures/results_comparison.png',dpi=140)
# fix run.json C03 parameter
rp=RES+'/run.json';d=json.load(open(rp))
for r in d['records']:
 if r['id']=='C03': r['parameters'].pop('bootstrap',None);r['parameters'].pop('seed',None)
json.dump(d,open(rp,'w'),indent=2)
# fix stage-summary text in validate_stages.py (does not change validated evidence)
vp=RUN+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/code/validate_stages.py'
s=open(vp).read().replace('with 500-resample bootstrap CIs; ','')
open(vp,'w').write(s)
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
print('comparison',sha(cp));print('figure',sha(BENCH+'/figures/results_comparison.png'));print('run.json',sha(rp))