import re
src = open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
i = src.find('def schedule')
j = src.find('def check_complete')
print(src[i:j][:6000])