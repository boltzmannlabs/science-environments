import json, urllib.request, urllib.error
key = "$KEY"
def fetch(url, doc_id, job_name):
    req = urllib.request.Request(url,
        data=json.dumps({'docId': doc_id, 'job_name': job_name}).encode(),
        headers={'Authorization': "[REDACTED]" + key, 'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        return {'http_error': e.code, 'body': e.read()[:200]}
for base in ['https://nodeapis.boltzmann.co/api/result', 'https://boltchemapis.boltzmann.co/api/result', 'https://app.boltzmann.co/api/result']:
    r = fetch(base, '6af8479c9850a93adf67cc3c', 'Boltz2')
    print(base, '->', str(r)[:200])
