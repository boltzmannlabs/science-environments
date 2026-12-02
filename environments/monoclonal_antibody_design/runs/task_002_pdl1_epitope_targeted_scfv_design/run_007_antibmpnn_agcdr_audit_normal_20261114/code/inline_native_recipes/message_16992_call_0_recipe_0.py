import json, urllib.request, os
key = "$KEY"
def fetch(doc_id, job_name):
    req = urllib.request.Request(
        'https://api.boltzmann.bio/api/result',
        data=json.dumps({'docId': doc_id, 'job_name': job_name}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=60))
for doc, name in [('6af8479c9850a93adf67cc3c','Boltz2'), ('6af8443c9850a93adf67ca50','epitope_abgen')]:
    try:
        r = fetch(doc, name)
        print(name, doc, '->', r.get('status'), 'keys:', list(r.get('OutputData', {}).keys()) if isinstance(r.get('OutputData'), dict) else r.get('OutputData'))
        with open(f'raw_{doc}.json','w') as f: json.dump(r, f, indent=1)
    except Exception as e:
        print(name, doc, 'ERROR', repr(e))
