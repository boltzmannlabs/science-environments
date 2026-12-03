from sci_tools import terminal
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
import re
txt=open(LEDGER).read()
print('total lines',len(txt.splitlines()))
# find import_return function
for fn in ['def cmd_import_return','def _import_return','def cmd_init','def cmd_validate','def cmd_import_plan','def cmd_record_review','def cmd_decide','def cmd_block','def cmd_reconcile']:
    idx=txt.find(fn)
    print(fn,'at',idx)
