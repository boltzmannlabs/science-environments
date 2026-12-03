txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
import re
for m in re.finditer(r'^    def (\w+)',txt,re.M):
    print(m.group(1))
