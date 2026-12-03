with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
def show(kw, n=8, w=400):
    print("="*20, kw)
    for m in list(re.finditer(re.escape(kw), text))[:n]:
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
show('linker', n=8)
show('scFv construct', n=4)
show('G4S', n=3)
show('Data and code', n=3)
show('availability', n=5, w=250)