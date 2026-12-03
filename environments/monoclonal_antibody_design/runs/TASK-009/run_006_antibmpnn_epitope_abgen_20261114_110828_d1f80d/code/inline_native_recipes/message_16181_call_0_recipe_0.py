import re, json
html = open('ggs.html', encoding='utf-8', errors='replace').read()
m = re.search(r'SMEVQLLESGGGL[A-Z]+', html)
seq = m.group(0)
i = m.start()
# evaluations block follows the protein object
tail = html[i:i+60000]
# find "evaluations":[ ... ] balanced-ish
ev = re.search(r'\\\"evaluations\\\":\[(.*?)\],\\\"', tail)
if ev:
    blob = '[' + ev.group(1) + ']'
    # unescape
    blob = blob.replace('\\\"','"').replace('\\\\','\\')
    try:
        data = json.loads(blob)
        print("n_evals:", len(data))
        for e in data:
            print(json.dumps(e)[:400])
    except Exception as ex:
        print("parse fail:", ex)
        print(blob[:3000])
