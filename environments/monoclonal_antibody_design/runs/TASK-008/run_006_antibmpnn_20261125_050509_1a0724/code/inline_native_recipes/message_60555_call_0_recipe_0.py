txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
lines=txt.splitlines()
for name in ['artifact','check_inputs','ready']:
    for i,l in enumerate(lines):
        if f'def {name}' in l:
            print(f"=== {name} ===")
            print('\n'.join(lines[i:i+35]))
            break
# WORKERS
import re
m=re.search(r'WORKERS\s*=\s*(\[[^\]]+\])',txt)
print('WORKERS:',m.group(1) if m else '?')
