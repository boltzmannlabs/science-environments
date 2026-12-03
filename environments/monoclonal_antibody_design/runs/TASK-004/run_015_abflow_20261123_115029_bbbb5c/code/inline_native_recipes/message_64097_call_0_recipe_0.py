import subprocess
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3','-c','''
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
lines=open(p).read().splitlines()
for i in range(322,348): print(i+1,lines[i])
'''],capture_output=True,text=True)
print(r.stdout)
