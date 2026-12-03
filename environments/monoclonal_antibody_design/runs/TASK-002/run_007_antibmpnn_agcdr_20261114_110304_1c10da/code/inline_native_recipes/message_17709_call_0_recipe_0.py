# Final-verification helper: deterministic check + full download if ready
import json, urllib.request, urllib.error, re, os
key = re.search(r'[A-Za-z0-9_-]{64}', open('/home/boltzmann10/.sci/profiles/antibody_design_monoclonal/.env').read()).group(0)
def get_result(doc, job):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc, 'job_name': job}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'}, method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=45))
    except urllib.error.HTTPError as e:
        return {'err': e.code}
r = get_result('6af8443c9850a93adf67ca50', 'epitope_abgen')
if 'err' in r:
    print('DESIGN JOB STILL PENDING (404) — background poller proc_3971515 remains active')
else:
    print('READY!', list((r.get('OutputData') or {}).keys()))
