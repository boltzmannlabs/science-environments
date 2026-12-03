import json, urllib.request
key = "$KEY"
def fetch(doc_id, job_name):
    req = urllib.request.Request(
        'https://nodeapis.boltzmann.co/api/result',
        data=json.dumps({'docId': doc_id, 'job_name': job_name}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=60))
for doc, name in [('6af8479c9850a93adf67cc3c','Boltz2'), ('6af8443c9850a93adf67ca50','epitope_abgen')]:
    try:
        r = fetch(doc, name)
        od = r.get('OutputData')
        print(name, doc, '-> status', r.get('status'), 'OutputData keys:', list(od.keys()) if isinstance(od, dict) else str(od)[:100])
        with open(f'raw_{doc}.json','w') as f: json.dump(r, f, indent=1)
    except Exception as e:
        print(name, doc, 'ERROR', repr(e))
