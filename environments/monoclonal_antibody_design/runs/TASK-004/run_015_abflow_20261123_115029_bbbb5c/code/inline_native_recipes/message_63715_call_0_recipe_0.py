import os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
for f in ('lcat_results/report_recovery.md','lcat_results/benchmark_comparison_recovery.csv','runs/s9_eval/metrics.json','runs/s9_eval/endpoint_definitions.json','review_manifest_v2.sha256','execution/v2_final_review.json'):
    print('deliverable',f,os.path.getsize(R+'/'+f),'bytes')
