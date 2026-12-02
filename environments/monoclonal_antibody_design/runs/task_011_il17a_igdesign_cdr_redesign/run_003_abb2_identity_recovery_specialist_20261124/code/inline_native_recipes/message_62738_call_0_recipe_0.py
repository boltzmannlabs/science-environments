import json
d=json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/inputs/native_cdrs.json'))
open('/tmp/rec_native_HL.fa','w').write(f">H\n{d['vh_seq']}\n>L\n{d['vl_seq']}\n")
print(open('/tmp/rec_native_HL.fa').read()[:120])
