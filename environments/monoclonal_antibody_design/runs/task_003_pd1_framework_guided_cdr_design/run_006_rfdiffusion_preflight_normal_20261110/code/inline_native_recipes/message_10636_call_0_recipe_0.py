import json,urllib.request
x=json.load(urllib.request.urlopen('https://zenodo.org/api/records/12602915',timeout=120))
for f in x['files']:
 print(f['key'],f['size'],f['links']['self'])
