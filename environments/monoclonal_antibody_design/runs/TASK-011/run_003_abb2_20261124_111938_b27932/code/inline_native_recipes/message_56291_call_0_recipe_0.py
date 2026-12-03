import json, hashlib, os
D='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
p=D+'/monoclonal-evidence-reviewer-v2.json'
d=json.load(open(p))
print('sha',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12],'worker',d.get('worker'),'phase',d.get('phase'),'run',d.get('run_id'),'findings',len(d.get('findings',[])))
# Verify artifact hashes against current on-disk files
bad=[]
for a in d.get('artifacts',[]):
    path=a['path']
    if not os.path.isabs(path): path='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/'+path
    if not os.path.isfile(path): bad.append((a['path'],'MISSING')); continue
    h=hashlib.sha256(open(path,'rb').read()).hexdigest()
    if h!=a['sha256']: bad.append((a['path'],f'{a["sha256"][:10]} vs {h[:10]}'))
print('bad artifacts:',len(bad))
for x in bad: print(' ',x)
