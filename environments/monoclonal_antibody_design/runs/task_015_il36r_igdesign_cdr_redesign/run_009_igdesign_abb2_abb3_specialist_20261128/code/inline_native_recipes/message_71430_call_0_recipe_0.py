import shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
shutil.copyfile(ROOT+'/results/il36r_results/raw/abb2_selected_sequences.json', ROOT+'/raw/selected_sequences_r1.json')
import os
os.makedirs(ROOT+'/raw/structures',exist_ok=True)
print('staged',ROOT+'/raw/selected_sequences_r1.json')
