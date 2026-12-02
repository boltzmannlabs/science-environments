import json, csv, glob, os
import numpy as np
EPI=[37,39,41,96,98]
def parse(f):
    ag,ab1,ab2=[],[],[]
    for line in open(f):
        if not line.startswith('ATOM'): continue
        ch=line[21]; atom=line[12:16].strip()
        el=line[76:78].strip() if len(line)>77 else atom[0]
        rec=(ch,int(line[22:26]),line[17:20].strip(),atom,el,float(line[30:38]),float(line[38:46]),float(line[46:54]))
        if ch=='A': ag.append(rec)
        elif ch in ('B','C'): ab1.append(rec) if ch=='B' else ab2.append(rec)
    return ag, ab1+ab2
results={}
for f in sorted(glob.glob('matched_*.pdb')):
    name=os.path.basename(f)[8:-4]
    ag,ab=parse(f)
    a_h=[r for r in ag if not r[3].startswith('H')]; b_h=[r for r in ab if not r[3].startswith('H')]
    ax=np.array([[r[5],r[6],r[7]] for r in a_h]); bx=np.array([[r[5],r[6],r[7]] for r in b_h])
    D=np.sqrt(((ax[:,None,:]-bx[None,:,:])**2).sum(-1))
    cov=set(k for k,r in enumerate(a_h) if r[1] in EPI and D[k].min()<5.0)
    hot=sorted(a_h[k][1] for k in cov)
    clashes=int((D<2.2).sum()); hb=0
    for k in range(D.shape[0]):
        for j in np.where(D[k]<3.5)[0]:
            if a_h[k][4] in ('N','O') and b_h[j][4] in ('N','O'): hb+=1
    conf=json.load(open(f'raw_matched/{name}/seed_42/predictions/{name}_summary_confidence_sample_0.json'))
    results[name]={'hotspots':hot,'n_hotspots':len(hot),'hbonds':hb,'clashes':clashes,
        'plddt':round(conf['plddt'],2),'ptm':round(conf['ptm'],4),'iptm':round(conf['iptm'],4),'ranking':round(conf['ranking_score'],4)}
    print(name,results[name])
json.dump(results,open('matched_interface_metrics.json','w'),indent=1)
with open('matched_interface_metrics.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['candidate','iptm','ptm','plddt','n_hotspots','hotspots','hbonds','clashes'])
    for k,v in results.items(): w.writerow([k,v['iptm'],v['ptm'],v['plddt'],v['n_hotspots'],'|'.join(map(str,v['hotspots'])),v['hbonds'],v['clashes']])
print('saved matched_interface_metrics.{json,csv}')
