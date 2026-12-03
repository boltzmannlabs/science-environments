import json, urllib.request
url='https://huggingface.co/api/models/wenda8759/AbFlow/tree/main?recursive=true&expand=false'
try:
    with urllib.request.urlopen(url, timeout=30) as r:
        data=json.load(r)
    paths=[x['path'] for x in data if 'path' in x]
    print('files',len(paths))
    for p in paths:
        if 'RAbD' in p or 'dataset' in p or 'test' in p or 'checkpoint' in p:
            print(p)
except Exception as e:
    print(type(e).__name__,e)
    raise
