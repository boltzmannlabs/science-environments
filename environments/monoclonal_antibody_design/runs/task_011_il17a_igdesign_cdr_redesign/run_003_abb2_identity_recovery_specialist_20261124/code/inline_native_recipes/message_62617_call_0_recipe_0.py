import os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
import csv
row=list(csv.DictReader(open(R+'/inputs/Afasevikumab-IL17A.csv')))[0]
print('native control row keys:',list(row)[:10])
print('KD',row['KD (nM)'],'Binder',row['Binder'])
# check native cdrs json
import json
print(json.dumps(json.load(open(R+'/inputs/native_cdrs.json')),indent=1))
