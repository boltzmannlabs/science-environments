with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
def show(kw, n=6, w=300):
    print("="*20, kw)
    cnt=0
    for m in re.finditer(re.escape(kw), text):
        cnt+=1
        if cnt>n: break
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
    if cnt==0: print('(none)')
for kw in ['VH', 'orientation', 'Construct', 'Gly', 'SSS', 'GSG', 'IgLM', 'trastuzumab', 'FW1.4', 'F5111', 'Supplementary Data', 'zenodo']:
    show(kw, n=3)