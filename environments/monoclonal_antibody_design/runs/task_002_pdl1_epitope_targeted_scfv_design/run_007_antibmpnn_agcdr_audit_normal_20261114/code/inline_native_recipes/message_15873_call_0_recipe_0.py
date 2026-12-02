with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
def show(kw, n=8, w=350):
    print("="*20, kw)
    for m in list(re.finditer(re.escape(kw), text))[:n]:
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
show('framework', n=10, w=250)
show('scaffold', n=6, w=250)
show('Data availability', n=2, w=600)