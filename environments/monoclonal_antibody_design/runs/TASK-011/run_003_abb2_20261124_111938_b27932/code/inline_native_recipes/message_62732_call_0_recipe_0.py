import json
d=json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/inputs/native_cdrs.json'))
open('/tmp/rec_native_H.fa','w').write('>H\n'+d['vh_seq']+'\n')
open('/tmp/rec_native_L.fa','w').write('>L\n'+d['vl_seq']+'\n')
print('VH len',len(d['vh_seq']),'VL len',len(d['vl_seq']))
