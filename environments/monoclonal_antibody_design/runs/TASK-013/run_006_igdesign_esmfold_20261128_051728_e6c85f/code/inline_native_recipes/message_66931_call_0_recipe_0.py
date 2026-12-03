from sci_tools import terminal
print(terminal("""/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c "
import pickle
for n in ['hcdr3_1shot','hcdr3_100','hcdr123_1shot','hcdr123_100']:
 d=pickle.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/raw/'+n+'_config.pkl','rb'))
 print(n, {k:d[k] for k in ['lmdesign_num_decoding_orders','lmdesign_num_pmpnn_seqs','lmdesign_num_lm_seqs','random_seed']})
 import csv
 p='/home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/raw/'+n+'.csv'
 print('  rows', sum(1 for _ in open(p))-1)
" """)["output"])
