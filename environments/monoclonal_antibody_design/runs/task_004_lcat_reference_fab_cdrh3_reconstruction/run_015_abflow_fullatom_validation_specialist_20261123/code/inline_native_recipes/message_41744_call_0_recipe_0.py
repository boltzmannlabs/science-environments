import re
src=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
# find import_plan and import_return arg parsing
for name in ['import_plan','import_return','record_review','decide']:
    i=src.find(f'def cmd_{name}')
    if i<0: i=src.find(f"'{name}'")
    print('===',name,'===')
    print(src[i:i+1200] if i>=0 else 'NOT FOUND')
