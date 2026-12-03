# Re-derive the exact BLOCKER with source lines, no new writes.
import re
src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read().splitlines()
for i,l in enumerate(src,1):
    if any(x in l for x in ["alias == native", "native_run_id') not in", "DELETE FROM returns", "cannot replace frozen specialist return", "def migrate_return_key", "def import_return"]):
        print(f'{i}: {l.strip()}')
