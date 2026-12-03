text = open('/home/boltzmann10/.sci/cache/scratch/pmc_text.txt').read()
import re
for kw in ['IGHV3-23','IGKV1-5','H965','D12']:
    for m in re.finditer(re.escape(kw), text):
        s = max(0, m.start()-700); e = min(len(text), m.end()+700)
        print('='*30, kw, m.start(), '='*30)
        print(text[s:e].replace('\n',' ')[:1500])
        print()
