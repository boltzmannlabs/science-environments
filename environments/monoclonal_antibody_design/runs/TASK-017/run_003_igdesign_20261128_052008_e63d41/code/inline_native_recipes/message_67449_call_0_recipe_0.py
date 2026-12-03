import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/raw/fold_set.json'; d=json.load(open(p))
for s in d:
    if s['id']=='hcdr123_rank1':
        s['id']='hcdr3_only_rank3_replicate'
        s['scope']='hcdr3_only'
        s['h1'],s['h2'],s['h3']='GYSFSTYW','IYPGDSYT','ARGAGIFDY'
        s['vh']=s['vh'].replace('GYTFTNYW','GYSFSTYW').replace('ARGEGVFDY','ARGAGIFDY')
        s['note']='As-submitted sequence was hcdr3_only_rank3; relabelled from the actual AF2 output sequence identity, not from intended rank.'
write_file(p,json.dumps(d,indent=2)+'\n')
# update job map key
jp=root+'/raw/af2_jobs.json'; j=json.load(open(jp))
j['hcdr3_only_rank3_replicate']=j.pop('hcdr123_rank1')
write_file(jp,json.dumps(j,indent=2)+'\n')
print('relabelled', [s['id'] for s in d])
print('fold sha',hashlib.sha256(open(p,'rb').read()).hexdigest())
