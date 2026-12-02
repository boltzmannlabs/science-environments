txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py').read()
lines=txt.splitlines()
for name in ['closure','routing']:
    for i,l in enumerate(lines):
        if l.startswith(f'def {name}'):
            print(f"=== {name} ===")
            print('\n'.join(lines[i:i+90]))
            break
