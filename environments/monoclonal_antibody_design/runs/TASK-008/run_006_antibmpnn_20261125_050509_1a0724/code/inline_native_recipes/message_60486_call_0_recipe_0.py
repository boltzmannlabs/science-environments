txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
lines=txt.splitlines()
# print import_return and initialize and validate
for name in ['import_return','initialize','validate','record_review','completion']:
    for i,l in enumerate(lines):
        if f'def {name}' in l:
            print(f"=== {name} @ line {i+1} ===")
            print('\n'.join(lines[i:i+80]))
            break
