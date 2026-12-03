# Validate s6 packaging + populate environment results/src trees + update comparison.md
import subprocess, json, hashlib, os, shutil
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
ENV='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# environment results tree for run_006 + run_007
for run in ('run_006_agcdr_diff_gap_input_h3','run_007_abflow_csp_ddg_selection_h3'):
    rd=f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/{run}'
    os.makedirs(rd+'/raw',exist_ok=True); os.makedirs(rd+'/structures',exist_ok=True)
# run_006 package: negative result record
r6={'run_id':'run_006_agcdr_diff_gap_input_h3','task_id':'task_004_lcat_reference_fab_cdrh3_reconstruction',
 'outcome':'negative','job':{'job_name':'agcdr_diff','doc_id':'6b056214c45f4015f0eb3825','state':'succeeded'},
 'finding':'service renumbered gapped VH contiguously; no H3 generated; sequences passthrough; 8 samples retained',
 'link':'../../../../../MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/runs/s2_agcdr/'}
json.dump(r6,open(f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/report.md','w'))
shutil.copyfile(NEW+'/runs/s2_agcdr/pilot_verdict.json',f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/raw/pilot_verdict.json')
shutil.copyfile(NEW+'/runs/s2_agcdr/out_manifest.json',f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_006_agcdr_diff_gap_input_h3/raw/out_manifest.json')
# run_007 package
r7d=f'{ENV}/results/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3'
shutil.copyfile(NEW+'/lcat_results/designed_sequences.fasta',r7d+'/sequences.fasta')
shutil.copyfile(NEW+'/lcat_results/metrics.json',r7d+'/metrics.json')
shutil.copyfile(NEW+'/lcat_results/shortlist.csv',r7d+'/shortlist.csv')
shutil.copyfile(NEW+'/lcat_results/benchmark_comparison.csv',r7d+'/benchmark_comparison.csv')
shutil.copyfile(NEW+'/lcat_results/report.md',r7d+'/report.md')
shutil.copyfile(NEW+'/runs/s5_eval/metrics_summary.json',r7d+'/raw/metrics_summary.json')
shutil.copyfile(NEW+'/runs/s5_eval/metrics_per_candidate.json',r7d+'/raw/metrics_per_candidate.json')
shutil.copyfile(NEW+'/runs/s7_csp/smoke/5bv7.pdb',r7d+'/structures/csp_fold_5bv7.pdb')
shutil.copyfile(NEW+'/runs/s4_freeze/freeze_manifest.json',r7d+'/raw/freeze_manifest.json')
runjson={'run_id':'run_007_abflow_csp_ddg_selection_h3','task_id':'task_004_lcat_reference_fab_cdrh3_reconstruction',
 'workflow_id':'wf-c-route-b','outcome':'completed-with-disclosures',
 'stages':[{'s7':'CSP single fold (ckpt e079d3cf; no pep file; antigen surface disclosed; shared GPU lock)'},
           {'s3':'AntiBMPNN realization job 6b059ec98b9d410520f99fee (32 seqs, window 96-114, antibmpnn_020; attempt1 6b059dbb failed icode parse preserved)'},
           {'s4':'freeze before unseal (d69b49f9)'},
           {'s5':'EP1-EP9 evaluation (AAR mean 0.2665 max 0.3158; CAAR 0.1667; structural endpoints at fold level; EP6/EP7 unavailable-by-construction)'}],
 'inputs':{'bridge':'glybridge v6 597fe83c (non-native placeholder, verified)','antigen':'d532ebca','native_reference_unsealed_at':'s5 only'},
 'source_package':f'{ENV}/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3/'}
json.dump(runjson,open(r7d+'/run.json','w'),indent=1)
# config for run_007
cfg={'use_subagent':True,'specialist_hierarchy':'antibody-specialist-v2 -> coordinator -> workers (research/review); MAIN executed science',
 'llm_model':'glm','llm_version':'5.3','tokens_used':{'input_output':'~950000','cache_reads':'~7400000'},'time_budget':{'minutes':'~420'},
 'scientific_settings_location':'hashed execution records under alternatives_without_epitope_abgen_20261124/.execution/'}
json.dump(cfg,open(f'{ENV}/configs/task_004_lcat_reference_fab_cdrh3_reconstruction/run_007_abflow_csp_ddg_selection_h3.json','w'),indent=2)
print('environment trees populated')
