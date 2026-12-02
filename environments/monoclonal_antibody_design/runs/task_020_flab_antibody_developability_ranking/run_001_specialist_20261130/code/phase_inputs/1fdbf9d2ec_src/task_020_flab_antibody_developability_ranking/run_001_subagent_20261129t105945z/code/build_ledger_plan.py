#!/usr/bin/env python3
"""Build the ledger plan in the runtime's exact expected shape."""
import hashlib, json, os
run='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
SRC=run+'/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RES=run+'/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
panel=SRC+'/inputs/scoring_panel/panel_unlabeled.csv'
labels=SRC+'/inputs/evaluation_labels/labels_restricted.csv'
freeze=SRC+'/code/method_freeze.json'
script=SRC+'/code/score_panel.py'
freeze_script=SRC+'/code/freeze_ranks.py'
eval_script=SRC+'/code/evaluate.py'
plan={
 'workflows':[
  {'id':'G1_progen2_small','objective':'Zero-shot ProGen2-Small autoregressive perplexity ranking of the frozen 4,275-pair G6.31 expression panel with signed correlations and matched comparison to the published ProGen2-Small row.'},
  {'id':'G2_esm2_150m','objective':'Independently scored zero-shot ESM-2 150M masked pseudo-perplexity ranking of the same frozen panel; distinct method family and input representation, signed correlations.'}],
 'endpoints':[
  {'id':'EP_row_scores','definition':{'protocol':'Native per-row heavy/light/mean perplexity for every complete pair; finite-score accounting','unit':'perplexity (exp mean NLL)'},'control_id':'shared frozen panel manifest'},
  {'id':'EP_top20','definition':{'protocol':'Deterministic top-20 by lowest mean perplexity, tie-break source_row asc, frozen before label join','unit':'ranks'},'control_id':'frozen score manifest'},
  {'id':'EP_corr','definition':{'protocol':'Signed Pearson r, Spearman rho and Kendall tau-b on identical matched finite rows; published favorable-positive values reported as separately labelled -raw','unit':'dimensionless'},'control_id':'matched row intersection; evaluator-only labels'},
  {'id':'EP_counts','definition':{'protocol':'scheduled, scored, failed, excluded and matched counts per method','unit':'rows'},'control_id':'full panel 4275 rows'}],
 'stages':[
  {'id':'SCORE_G1','workflow':'G1_progen2_small','operation':'zero_shot_perplexity','tool':'score_panel.py --method G1_progen2_small','version':'progen2-small-hf-43237a0b;transformers4.44.2','parameters':{'seed':42,'device':'cuda','dtype':'fp16','chain':'separate_average'},'inputs':[{'path':panel,'sha256':sha(panel),'role':'unlabeled_scoring_panel'},{'path':script,'sha256':sha(script),'role':'scorer'}],'depends_on':[],'outputs':[{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/scores_G1_progen2_small_0000_0500.csv','role':'shard0'}],'required_endpoints':['EP_row_scores','EP_counts'],'kind':'manual'},
  {'id':'SCORE_G2','workflow':'G2_esm2_150m','operation':'zero_shot_pseudo_perplexity','tool':'score_panel.py --method G2_esm2_150m','version':'esm2_t30_150M-a695f604;transformers4.44.2','parameters':{'seed':42,'device':'cuda','dtype':'fp32','chain':'separate_average'},'inputs':[{'path':panel,'sha256':sha(panel),'role':'unlabeled_scoring_panel'},{'path':script,'sha256':sha(script),'role':'scorer'}],'depends_on':[],'outputs':[{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/scores_G2_esm2_150m_0000_0500.csv','role':'shard0'}],'required_endpoints':['EP_row_scores','EP_counts'],'kind':'manual'},
  {'id':'FREEZE_RANK','workflow':'G1_progen2_small','operation':'freeze_ranking','tool':'freeze_ranks.py','version':'1.0','parameters':{'rule':'lowest_mean_ppl_then_source_row','label_access':False},'inputs':[{'path':freeze_script,'sha256':sha(freeze_script),'role':'freezer'},{'path':freeze,'sha256':sha(freeze),'role':'method_freeze'}],'depends_on':['SCORE_G1','SCORE_G2'],'outputs':[{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/ranking_freeze_manifest.json','role':'freeze_manifest'}],'required_endpoints':['EP_top20'],'kind':'manual'},
  {'id':'EVAL_LABELS','workflow':'G1_progen2_small','operation':'evaluate_signed_correlations','tool':'evaluate.py','version':'1.0','parameters':{'pearson':'scipy.pearsonr','spearman':'scipy.spearmanr','kendall':'scipy.kendalltau_variant_b','inverted':'negative_raw'},'inputs':[{'path':eval_script,'sha256':sha(eval_script),'role':'evaluator'},{'path':labels,'sha256':sha(labels),'role':'evaluator_only_labels'},{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/ranking_freeze_manifest.json','role':'frozen_predictions','from_stage':'FREEZE_RANK'}],'depends_on':['FREEZE_RANK'],'outputs':[{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/raw/evaluation_native.json','role':'native_evaluation'}],'required_endpoints':['EP_corr','EP_counts'],'kind':'manual'},
  {'id':'PACKAGE_G2','workflow':'G2_esm2_150m','operation':'package_independent_comparison','tool':'package_results.py','version':'1.0','parameters':{'scope':'G2 paired with shared G1 comparator'},'inputs':[{'path':eval_script,'sha256':sha(eval_script),'role':'evaluator'}],'depends_on':['EVAL_LABELS'],'outputs':[{'path':'results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/benchmark_comparison.csv','role':'comparison'}],'required_endpoints':['EP_corr'],'kind':'manual'}]
}
p=run+'/research/execution_plan.json'
json.dump(plan,open(p,'w'),indent=2)
print(p,sha(p))