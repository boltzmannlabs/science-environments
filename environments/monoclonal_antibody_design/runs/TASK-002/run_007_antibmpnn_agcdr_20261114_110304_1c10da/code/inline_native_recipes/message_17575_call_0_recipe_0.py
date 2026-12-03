import json, urllib.request, urllib.error, re
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def get(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization':"[REDACTED]"+key,'Content-Type':'application/json'}, method='GET')
    try:
        r = json.load(urllib.request.urlopen(req, timeout=30))
        return 'OUTPUT EXISTS: ' + str(list((r.get('OutputData') or {}).keys()))[:200]
    except urllib.error.HTTPError as e:
        return f'HTTP {e.code} {e.read()[:60]}'
# older epitope_abgen job from 20261110 (other session, same org?)
print('old job 6af35ed3b6700df594cdf77b:', get('6af35ed3b6700df594cdf77b','epitope_abgen'))
print('my job  6af8443c9850a93adf67ca50:', get('6af8443c9850a93adf67ca50','epitope_abgen'))
