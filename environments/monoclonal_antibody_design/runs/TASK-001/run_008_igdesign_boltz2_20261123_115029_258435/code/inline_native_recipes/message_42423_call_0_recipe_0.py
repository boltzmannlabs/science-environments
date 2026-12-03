import subprocess
dec={}
for line in open('decisions.txt'):
    line=line.strip()
    if not line: continue
    parts=line.split('|')
    dec[parts[0]]=parts[1:]
# remap integrity -> S0_prep_freeze
for k in dec:
    if dec[k][2]=='integrity': dec[k][2]='S0_prep_freeze'
fails=[]
for fid,(decision,reason,stages) in sorted(dec.items()):
    args=['/home/boltzmann10/anaconda3/bin/python','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py',
          '--root','/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution',
          'decide','--finding-id',fid,'--decision',decision,'--reason',reason,'--stages']+stages.split(',')
    r=subprocess.run(args,capture_output=True,text=True)
    if r.returncode: fails.append((fid,r.stderr[-150:]))
print('failures:',fails)
