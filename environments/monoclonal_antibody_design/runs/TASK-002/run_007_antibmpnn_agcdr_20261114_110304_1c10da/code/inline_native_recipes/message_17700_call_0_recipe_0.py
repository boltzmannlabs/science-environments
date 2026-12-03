import json, urllib.request, urllib.error, re, time
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def check(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=45))
        return r
    except urllib.error.HTTPError as e:
        return {'err': e.code}
# check both design job and its underlying job docs
for doc in ['6af8443c9850a93adf67ca50']:
    r = check(doc, 'epitope_abgen')
    print(doc, 'epitope_abgen ->', 'READY' if 'err' not in r else f"pending {r['err']}")
