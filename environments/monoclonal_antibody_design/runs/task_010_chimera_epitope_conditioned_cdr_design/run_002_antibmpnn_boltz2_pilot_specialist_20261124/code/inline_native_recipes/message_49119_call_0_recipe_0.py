import json, glob, os
# The log line is truncated in the transcript; the full return lives in the delegation result payload / result JSON files.
base = '/home/boltzmann10/.sci/cache/delegation'
hits = []
for p in glob.glob(base + '/**/*.json', recursive=True):
    try:
        if os.path.getsize(p) > 5_000_000: continue
        t = open(p, errors='replace').read()
    except Exception: continue
    if 'coordinator' in t and 'task_010_chimera' in t and 'schema_version' in t:
        hits.append((os.path.getsize(p), p))
for s, p in sorted(hits, reverse=True)[:10]:
    print(s, p)
print('---- also check delegation result records ----')
for p in glob.glob('/home/boltzmann10/.sci/cache/delegation/live/deleg_2c6853f3/*'):
    print(os.path.getsize(p), p)
print(open('/home/boltzmann10/.sci/cache/delegation/live/deleg_2c6853f3/manifest.json').read())