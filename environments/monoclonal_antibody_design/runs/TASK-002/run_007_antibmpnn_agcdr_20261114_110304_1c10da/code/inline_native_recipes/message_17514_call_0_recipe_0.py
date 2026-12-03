import re, json, urllib.request, urllib.error
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def call(path, payload):
    req = urllib.request.Request('https://nodeapis.boltzmann.co'+path,
        data=json.dumps(payload).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code, 'body': e.read()[:200]}
# tool-log via NodeAPI like the plugin does
r = call('/api/tool-log', {'docId': '6af8443c9850a93adf67ca50', 'job_name': 'epitope_abgen'})
print('tool-log:', json.dumps(r)[:500] if not isinstance(r, dict) or 'err' not in r else r)
# also try v3 control doc for comparison (that one completed)
r2 = call('/api/tool-log', {'docId': '6af8479c9850a93adf67cc3c', 'job_name': 'Boltz2'})
print('v3 tool-log:', json.dumps(r2)[:300] if not isinstance(r2, dict) or 'err' not in r2 else r2)
