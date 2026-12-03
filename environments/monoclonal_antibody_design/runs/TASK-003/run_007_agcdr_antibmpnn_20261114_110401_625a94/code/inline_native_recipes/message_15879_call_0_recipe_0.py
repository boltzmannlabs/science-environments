import re, html
raw = open('pmc.html', encoding='utf-8', errors='ignore').read()
# strip tags
txt = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', raw, flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', txt)
txt = html.unescape(txt)
txt = re.sub(r'[ \t]+', ' ', txt)
open('pmc.txt','w').write(txt)
print(len(txt))
for kw in ['H965', 'IGHV3-23', 'IGKV1-5', 'Supplementary Table 4', 'framework']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), txt)]
    print(kw, '->', len(idxs), 'hits')
