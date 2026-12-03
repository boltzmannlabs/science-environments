with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
def show(kw, n=8, w=400):
    print("="*20, kw)
    for m in list(re.finditer(re.escape(kw), text))[:n]:
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
show('35TL', n=4)
show('EMD-77181', n=3)
show('PD-L1 scFv', n=6)
show('470', n=4)
show('expressed and purified', n=3)