import json, urllib.request, urllib.parse

key = None
for line in open('/home/boltzmann10/.sci/.env'):
    if line.startswith('BOLTZMANN_API_KEY='):
        key = line.strip().split('=',1)[1].strip().strip('"').strip("'")

BASE = 'https://nodeapis.boltzmann.co'

# memory: apiToken in query string
qs = urllib.parse.urlencode({'apiToken': key})
for path in ('/api/get-projects',):
    try:
        req = urllib.request.Request(f"{BASE}{path}?{qs}")
        with urllib.request.urlopen(req, timeout=30) as r:
            print(path, r.status, r.read().decode()[:600])
    except urllib.error.HTTPError as e:
        print(path, e.code, e.read().decode()[:300])
    except Exception as e:
        print(path, 'ERR', str(e)[:200])
