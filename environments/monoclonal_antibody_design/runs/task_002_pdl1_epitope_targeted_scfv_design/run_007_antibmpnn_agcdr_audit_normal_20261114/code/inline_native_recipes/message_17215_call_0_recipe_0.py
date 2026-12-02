import json, urllib.request, urllib.error
key = "$KEY"
def fetch(doc_id, job_name):
    req = urllib.request.Request('https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc_id, 'job_name': job_name}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'},
        method='GET')
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {'http_error': e.code, 'body': e.read()[:300]}
r = fetch('6af8479c9850a93adf67cc3c', 'Boltz2')
print('Boltz2 v3 status:', r.get('status'))
od = r.get('OutputData') or {}
print('OutputData keys:', list(od.keys()) if isinstance(od, dict) else str(od)[:150])
with open('raw_6af8479c9850a93adf67cc3c.json','w') as f: json.dump(r, f, indent=1)
# grab outputs.zip link and download immediately
import os
if isinstance(od, dict) and 'zip_path' in od:
    link = od['zip_path']['download_link']
    link = link[0] if isinstance(link, list) else link
    os.makedirs('h5_control_v3_raw', exist_ok=True)
    req2 = urllib.request.Request(link)
    with urllib.request.urlopen(req2, timeout=120) as resp, open('h5_control_v3_raw/outputs.zip','wb') as out:
        out.write(resp.read())
    print('downloaded outputs.zip', os.path.getsize('h5_control_v3_raw/outputs.zip'), 'bytes')
