src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
import re
for m in re.finditer(r"def \w+", src):
    print(m.group(0), m.start())
