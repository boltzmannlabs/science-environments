import re, json
html = open('ggs.html', encoding='utf-8', errors='replace').read()
# find embedded JSON data (Next.js etc.)
for m in re.finditer(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S):
    print("NEXT_DATA len", len(m.group(1)))
    open('ggs_next.json','w').write(m.group(1))
# other embedded json blobs
for m in re.finditer(r'([A-Za-z_0-9]+)\s*:\s*(JSON\.parse\([^)]*\))', html):
    pass
# search for sequences: long AA strings
aas = re.findall(r'[ACDEFGHIKLMNPQRSTVWY]{60,}', html)
seen=set()
for s in aas:
    if s not in seen:
        seen.add(s)
        print(len(s), s[:80], '...' if len(s)>80 else '')
