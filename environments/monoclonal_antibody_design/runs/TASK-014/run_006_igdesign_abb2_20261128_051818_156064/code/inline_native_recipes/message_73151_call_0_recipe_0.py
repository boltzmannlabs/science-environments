from sci_tools import terminal
import json,hashlib,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
files=["results/fxi_results_v2/designed_sequences.fasta","results/fxi_results_v2/shortlist.csv","results/fxi_results_v2/metrics.json","results/fxi_results_v2/benchmark_comparison.csv","results/fxi_results_v2/report.md","results/scrmsd_abb2_and_prior.json","results/scrmsd_6hhc_phase.json","results/panel_phase.json","src/results/control_checks.json","configs/abb2_addendum.json","configs/abb2_timestamp_erratum.json","configs/corrected_plan.json"]
man={"phase":"alternatives_20261128T170632Z_v2","files":{f:hashlib.sha256(open(N+"/"+f,'rb').read()).hexdigest() for f in files},
 "expected":{"abb3_native_fv":0.8405489281921306,"abb3_best_fv":0.8643278092175416,"abb3_beats":False,
             "abb2_native_fv":0.5626661011471331,"abb2_best_fv":0.5272084178024968,"abb2_wins":["altA_hcdr3_r022","altA_hcdr3_r080"],
             "counts":{"armA_new_draws":0,"armA_source_rows":200,"armA_selected":12,"armB_draws":12,"armB_distinct":9,"armB_selected":8,"panel_models":21}}}
p=N+"/review/final_manifest_v2.json";json.dump(man,open(p,"w"),indent=1)
print("manifest",hashlib.sha256(open(p,'rb').read()).hexdigest())