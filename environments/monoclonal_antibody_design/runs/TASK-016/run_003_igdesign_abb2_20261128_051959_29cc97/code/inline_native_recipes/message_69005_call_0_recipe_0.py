import json,hashlib,csv
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
rev=json.load(open(R+'/research/monoclonal-evidence-reviewer-v2.result_review.json'))
print('=== hash check of review artifacts ===')
for a in rev['artifacts']:
 p=a['path'] if a['path'].startswith('/') else R+'/'+a['path']
 try:
  h=hashlib.sha256(open(p,'rb').read()).hexdigest()
  print(('OK ' if h==a['sha256'] else 'DIFF'),p.split('/')[-1],h[:12],a['sha256'][:12])
 except Exception as e: print('MISSING',p.split('/')[-1],e)
