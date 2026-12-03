import subprocess
dec={}
for line in open('decisions.txt'):
    line=line.strip()
    if not line: continue
    parts=line.split('|')
    dec[parts[0]]=parts[1:]
for k in dec:
    if dec[k][2]=='integrity': dec[k][2]='S0_prep_freeze'
retry=['AG-007','SC-020','BA-001','BA-002','BA-004','BA-007','WF-006','WF-008','ER-005']
fails=[]
for fid in retry:
    decision,reason,stages=dec[fid]
    args=['/home/boltzmann10/anaconda3/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py',
          '--root','/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution',
          'decide','--finding-id',fid,'--decision',decision,'--reason',reason,'--stages',stages]
    r=subprocess.run(args,capture_output=True,text=True)
    if r.returncode: fails.append((fid,r.stderr[-150:]))
print('failures:',fails)
