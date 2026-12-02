import re
txt = open('pmc.txt').read()
for kw in ['H965', 'IGHV3-23', 'IGKV1-5']:
    print('='*20, kw)
    for m in re.finditer(re.escape(kw), txt):
        s = max(0, m.start()-700); e = min(len(txt), m.end()+700)
        print(txt[s:e].replace('\n',' '))
        print('-'*40)
