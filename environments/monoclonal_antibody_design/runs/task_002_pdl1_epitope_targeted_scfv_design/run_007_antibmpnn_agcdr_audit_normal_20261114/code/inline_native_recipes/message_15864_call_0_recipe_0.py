> 
with open('/home/boltzmann10/.sci/cache/scratch/germinal_paper_full.txt') as f:
    text = f.read()
import re
# Print contexts around H5 and PD-L1 mentions
def show(kw, n=6, w=400):
    print("="*20, kw)
    for m in list(re.finditer(re.escape(kw), text))[:n]:
        s = max(0, m.start()-w); e = min(len(text), m.end()+w)
        print(text[s:e].replace('\n',' '))
        print('---')
show('H5')