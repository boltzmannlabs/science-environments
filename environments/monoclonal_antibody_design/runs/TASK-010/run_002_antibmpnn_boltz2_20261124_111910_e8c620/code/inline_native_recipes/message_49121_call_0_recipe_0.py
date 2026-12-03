import glob, os, json
# search all delegation logs (completed ones get archived elsewhere); look for the final coordinator JSON "child_returns"
for p in glob.glob('/home/boltzmann10/.sci/cache/delegation/**/task-0.log', recursive=True):
    t = open(p, errors='replace').read()
    if 'child_returns' in t and 'task_010' in t:
        print(os.path.getsize(p), p, t.count('child_returns'))
print('---- archives ----')
for d in ['/home/boltzmann10/.sci/cache/delegation/done', '/home/boltzmann10/.sci/cache/delegation/archive']:
    print(d, os.path.isdir(d), len(os.listdir(d)) if os.path.isdir(d) else '')