txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
import re
for pat in ['WORKERS','DECISIONS','JOB_STATES']:
    for m in re.finditer(rf'^{pat}\s*=.*$',txt,re.M):
        print(m.group(0))
