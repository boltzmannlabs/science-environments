import json
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
amd=json.load(open(PHASE+'/research/amendment_E3_frozen.json'))
# add ABB3 published row as matched native control reference
amd['matched_native_control']['published_ABB3_row']={"HCDR1":0.6263,"HCDR2":0.3967,"HCDR3":1.1363,"HCDR123":0.8428,"Fv":0.5498}
amd['matched_native_control']['ABB3_tolerance']={"per_CDR_angstrom":0.50,"Fv_angstrom":0.30}
json.dump(amd,open(PHASE+'/research/amendment_E3_frozen.json','w'),indent=2)
# patch scorer to use ABB3 row
p=PHASE+'/src/code/eval_abb3_scrmsd.py'; s=open(p).read()
s=s.replace("pub = amendment['native_control']['published_ABB2_row']","pub = amendment['matched_native_control']['published_ABB3_row']")
open(p,'w').write(s)
print('ABB3 native reference row set prospectively before measurement')
