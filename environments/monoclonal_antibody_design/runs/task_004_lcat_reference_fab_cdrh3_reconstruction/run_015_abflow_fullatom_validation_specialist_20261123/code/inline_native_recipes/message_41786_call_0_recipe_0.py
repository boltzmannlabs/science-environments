src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
import re
# find stage kind handling
for pat in ['manual','remote','KINDS','def check_complete','def import_plan','blocked']:
    for m in re.finditer(re.escape(pat), src):
        i=m.start()
        seg=src[max(0,i-200):i+400]
        print('>>>',pat,'@',i)
        print(seg[:600].replace('\n',' | ')[:600])
        print()
        break
