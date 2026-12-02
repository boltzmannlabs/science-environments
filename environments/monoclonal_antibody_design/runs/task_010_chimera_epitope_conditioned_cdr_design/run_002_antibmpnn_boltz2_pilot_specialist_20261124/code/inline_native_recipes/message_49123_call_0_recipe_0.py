import json
t = open('/home/boltzmann10/.sci/cache/delegation/live/deleg_8cc20b94/task-0.log', errors='replace').read()
lines = t.split('\n')
for idx, ln in enumerate(lines):
    if 'child_returns' in ln:
        print('LINE', idx, 'len', len(ln), ln[:200])
        print('...tail:', ln[-300:])