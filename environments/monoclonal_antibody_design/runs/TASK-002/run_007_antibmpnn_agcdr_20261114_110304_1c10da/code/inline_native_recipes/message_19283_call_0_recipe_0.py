import json, csv
ms=json.load(open('raw/metrics_summary.json'))
with open('metrics.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['population','n','metric','mean','std','min','max','unit','source'])
    for pop, d in ms.items():
        n_=d.get('n','')
        for k,v in d.items():
            if isinstance(v,dict) and 'mean' in v:
                w.writerow([pop,n_,k,round(v['mean'],4),round(v.get('std',0),4) if v.get('std') is not None else '',
                            round(v.get('min',0),4) if v.get('min') is not None else '',
                            round(v.get('max',0),4) if v.get('max') is not None else '',
                            'AAR/CAAR: fraction; RMSD: angstrom; TMscore/LDDT/DockQ: score','raw/metrics_summary.json'])
print('metrics.csv rows:', sum(1 for _ in open('metrics.csv'))-1)
import hashlib
lines=open('CHECKSUMS.sha256').read().splitlines()
have={l.split()[1] for l in lines if l.strip()}
add=''
for fn in ['candidates.csv','sequences.fasta','metrics.csv']:
    if fn not in have:
        add+=hashlib.sha256(open(fn,'rb').read()).hexdigest()+'  '+fn+'\n'
open('CHECKSUMS.sha256','a').write(add)
print('checksums current')
