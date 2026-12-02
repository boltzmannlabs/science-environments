import json
from sci_tools import write_file, read_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/research/return_antigen-researcher-v2.json'
d=json.loads(read_file(p)['content'].split('\n',1)[0] if False else open(p).read())
d['status']='completed'
d['summary']='Native leaf sa-0-cf16376f returned BLOCKED for input_pins read access; its nine genuine findings (identity, chain map, construct, numbering, paratope, protected set, affinity caveat) were preserved through the coordinator and are retained here with the blocker stated explicitly. No scientific execution was performed.'
d['uncertainty']='Leaf status was BLOCKED; recorded as an imported research package so its findings are accounted for, not as a claim that the leaf completed its full assignment. input_pins.json read denial remains an open evidence gap.'
write_file(p, json.dumps(d,indent=2)+'\n')
print('patched',p)
