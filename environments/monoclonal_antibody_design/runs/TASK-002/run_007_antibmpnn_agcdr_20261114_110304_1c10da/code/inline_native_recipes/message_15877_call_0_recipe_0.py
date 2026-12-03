with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
def show(kw, n=8, w=500):
    print("="*20, kw)
    for m in list(re.finditer(re.escape(kw), text))[:n]:
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
show('Experimental characterization', n=2, w=100)
# find the framework selection section fully
i = text.find('Framework selection')
print(text[i:i+3000].replace('\n',' ') if i>=0 else 'not found')