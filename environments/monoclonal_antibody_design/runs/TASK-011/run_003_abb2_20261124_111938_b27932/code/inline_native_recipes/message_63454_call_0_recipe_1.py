import os
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
for f in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']:
    p=REC+'/il17a_results/'+f; print(f,os.path.isfile(p),os.path.getsize(p) if os.path.isfile(p) else 0)
