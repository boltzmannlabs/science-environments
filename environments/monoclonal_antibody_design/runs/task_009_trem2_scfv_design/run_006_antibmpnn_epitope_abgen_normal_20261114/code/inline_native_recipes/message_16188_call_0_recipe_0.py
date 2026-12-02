import re, json
html = open('ggs.html', encoding='utf-8', errors='replace').read()
m = re.search(r'SMEVQLLESGGGL[A-Z]+', html)
i = m.start()
tail = html[i:i+200000]
ev = re.search(r'\\\"evaluations\\\":\[(.*?)\],\\\"(structureImageUrl|author|designMethod)', tail)
blob = '[' + ev.group(1) + ']'
blob = blob.replace('\\\\"','"').replace('\\\\','\\')
# also unescape unicode
try:
    data = json.loads(blob, strict=False)
except Exception as ex:
    print("strict parse fail:", ex)
    # try progressive repair: the issue may be nested quotes in schema
    data=None
if data:
    print("n_evals:", len(data))
    out=[]
    for e in data:
        name = e.get('metric',{}).get('name')
        slug = e.get('metric',{}).get('slug')
        src = e.get('metadata',{}).get('source')
        val = e.get('value') if 'value' in e else e.get('metadata',{}).get('value')
        out.append((name,slug,src,str(val)[:120]))
        print(out[-1])
    json.dump(data, open('ggs_evaluations.json','w'), indent=1)
