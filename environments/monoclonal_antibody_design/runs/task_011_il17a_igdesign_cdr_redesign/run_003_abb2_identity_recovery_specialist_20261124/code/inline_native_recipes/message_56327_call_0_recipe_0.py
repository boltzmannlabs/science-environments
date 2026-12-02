import json, subprocess, hashlib, os
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
st=json.loads(subprocess.check_output(['python3',LEDGER,'--root',R,'status']).decode())
cc=json.loads(subprocess.check_output(['python3',LEDGER,'--root',R,'check-complete']).decode())
print('LEDGER COMPLETE:',cc['complete'],'| reasons:',cc['reasons'])
print('active completed stages:',[s['id'] for s in st['stages'] if s['state']=='completed' and not s.get('superseded_by')])
print('worker coverage:',st['worker_coverage'])
print('findings:',len(st['findings']),'| undecided:',sum(1 for f in st['findings'] if not f.get('decision')))
print('final review verdict:',st['reviews'][0]['verdict'] if st['reviews'] else None)
print('result endpoints:')
for e in st['endpoint_results']:
    if e['stage'] in ('S_boltz2_metrics_v3','S_benchmark_comparison_v4','S_igdesign_hcdr3_aar','S_igdesign_hcdr123_aar'):
        print(' ',e['stage'],'->',[x['id'] for x in e['endpoints']])
# Deliverable package
P=R+'/results/run_001_full_stack'
print('PACKAGE:',P,'exists',os.path.isdir(P))
print(' files:',sorted(os.listdir(P)))
