import json, csv
ms=json.load(open('raw/metrics_summary.json'))
with open('metrics.csv','w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['population','n','metric','mean','std','min','max','unit','source'])
    for pop, d in ms.items():
        if not isinstance(d, dict):
            continue
        n_=d.get('n','')
        for k,v in d.items():
            if isinstance(v,dict) and 'mean' in v:
                w.writerow([pop,n_,k,round(v['mean'],4),
                            round(v['std'],4) if isinstance(v.get('std'),(int,float)) else '',
                            round(v['min'],4) if isinstance(v.get('min'),(int,float)) else '',
                            round(v['max'],4) if isinstance(v.get('max'),(int,float)) else '',
                            'AAR/CAAR: fraction; RMSD: angstrom; TMscore/LDDT/DockQ: score','raw/metrics_summary.json'])
print('metrics.csv rows:', sum(1 for _ in open('metrics.csv'))-1)
import hashlib
have={l.split()[1] for l in open('CHECKSUMS.sha256') if len(l.split())>1}
add=''.join(hashlib.sha256(open(fn,'rb').read()).hexdigest()+'  '+fn+'\n'
            for fn in ['candidates.csv','sequences.fasta','metrics.csv'] if fn not in have)
open('CHECKSUMS.sha256','a').write(add)
print('checksums current')
