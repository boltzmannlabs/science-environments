import re
txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
m=re.search(r'WORKERS\s*=\s*\((.*?)\)',txt,re.S)
print('WORKERS tuple:',m.group(1))
