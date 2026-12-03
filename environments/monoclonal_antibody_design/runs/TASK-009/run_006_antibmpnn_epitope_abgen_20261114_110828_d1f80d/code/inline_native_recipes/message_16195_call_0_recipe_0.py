import re, json
html = open('ggs.html', encoding='utf-8', errors='replace').read()
idx = html.find('evaluations')
# Escaping is \\\": i.e. in file the quote is preceded by 2 backslashes (repr showed 4 = 2 actual)
# So decode: replace \\\\" -> "  (two backslashes + quote)  and \\\\ -> \\  in order
start = html.find('[', idx)
# find matching close: scan for "],\\\"structureImageUrl or similar end after evaluations array
tail = html[start:start+300000]
m = re.search(r'\],\\\\"(?:structureImageUrl|author|designMethod|id)', tail)
blob = tail[:m.start()+1]
# unescape two-level
s = blob.replace('\\\\\\"', '"').replace('\\\\\\\\', '\\')
# after first unescape there may still be \" left
s = s.replace('\\"', '"')
try:
    data = json.loads(s)
    print("OK n_evals:", len(data))
    json.dump(data, open('ggs_evaluations.json','w'), indent=1)
    for e in data:
        mn = e.get('metric',{}).get('name'); sl = e.get('metric',{}).get('slug')
        src = e.get('metadata',{}).get('source')
        v = e.get('value', e.get('metadata',{}).get('value'))
        print(f"{sl:40s} | {str(mn)[:45]:45s} | {str(src)[:20]:20s} | {str(v)[:100]}")
except Exception as ex:
    print("FAIL", ex); print(s[:500]); print('...'); print(s[-500:])
