from pathlib import Path
import numpy as np, json, csv, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def sha(p):
    h=hashlib.sha256(); f=open(p,'rb')
    for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
def rcsv(p): return list(csv.DictReader(open(p)))
def wjson(p,o): json.dump(o,open(p,'w'),indent=2)

c1=rcsv(R1/'candidates.csv'); c2=rcsv(R2/'candidates.csv'); m1=rcsv(R1/'metrics.csv'); m2=rcsv(R2/'metrics.csv')
b1=rcsv(R1/'benchmark_comparison.csv'); b2=rcsv(R2/'benchmark_comparison.csv'); s1=rcsv(R1/'shortlist.csv'); s2=rcsv(R2/'shortlist.csv')
missing=json.load(open(OUT/'missing_endpoint_metrics.json'))
# Map by entity/candidate_id
c2by={r['entity']:r for r in c2} if 'entity' in c2[0] else {r['candidate_id']:r for r in c2}
ids=['reference','s02','s06','s08','s14','s15','s18']
# Build unified rows
# sequences: from run1 fasta
seqs={}
cur=None
for line in open(R1/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>'): cur=l[1:]; seqs[cur]={}
    else: seqs[cur]['scfv']=seqs.get(cur,{}).get('scfv','')+l
# candidates have vh/vl columns
candrows=[]
for r in c1:
    cid=r['candidate_id']; sid=cid.replace('cet_008_r1_','')
    candrows.append({'id':sid,'vh':r['vh'],'vl':r['vl'],'scfv':r['scfv'],'n_mut':r['n_mutations'],'cdr_recovery':r['cdr_recovery'],'full_recovery':r['full_recovery'],'mutations':r['mutations'],'sha12':r['sha256_12'],'sample':r['sample']})
# reference fasta from run1 sequences? run1 fasta only has 6 candidates; reference seq from run2 fasta?
refseqs={}
cur=None
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>'): cur=l[1:]; refseqs[cur]={'vh':'','vl':'','scfv':''}
    else:
        if 'vh' in cur.lower(): refseqs[cur]['vh']+=l
        elif 'vl' in cur.lower(): refseqs[cur]['vl']+=l
        else: refseqs[cur]['scfv']+=l
print('run2 fasta headers:',list(refseqs.keys()))
# Reference scFv: concat? Use candidate scfv of reference? run1 cand has no reference row.
# Check run2 fasta first entry
print({k:v for k,v in list(refseqs.items())[:1]})
