import pandas as pd
for run in ['run_003_antibmpnn_hcdr3_redesign','run_004_antibmpnn_hcdr123_redesign']:
    d = pd.read_csv(f'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_015_il36r_igdesign_cdr_redesign/{run}/raw/antibmpnn_generation_metrics.csv')
    print(run, 'cols:', list(d.columns))
    print(d.head(3).to_string()[:600])
