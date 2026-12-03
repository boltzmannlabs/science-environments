import pandas as pd
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/results/il36r_results/raw'
for tag in ['hcdr3','hcdr123']:
    m=pd.read_csv(f'{ROOT}/antibmpnn_{tag}_results.csv')
    print(tag,'score min/max/mean',round(m.score.min(),4),round(m.score.max(),4),round(m.score.mean(),4),'seq_recovery range',round(m.seq_recovery.min(),3),round(m.seq_recovery.max(),3))
