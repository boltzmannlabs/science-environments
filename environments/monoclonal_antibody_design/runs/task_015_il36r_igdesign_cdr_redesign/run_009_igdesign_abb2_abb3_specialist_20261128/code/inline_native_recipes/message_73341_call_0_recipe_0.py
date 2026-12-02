import pandas as pd, json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; RAW=PHASE+'/results/il36r_results/raw'
nat=json.load(open(PHASE+'/src/inputs/native_cdrs.json'))
B=pd.read_csv(RAW+'/design_b_samples.csv'); A=json.load(open(RAW+'/design_a_selected.json')); C=pd.read_csv(RAW+'/design_c_variants.csv')
print('B cols',list(B.columns),'rows',len(B))
print(B.head(3).to_string())
print('A sample CDRs',A[0].get('cdrs'),'count',len(A))
print('C cols',list(C.columns))
print('native CDRs',{k:nat[k] for k in ['hcdr1','hcdr2','hcdr3']})
