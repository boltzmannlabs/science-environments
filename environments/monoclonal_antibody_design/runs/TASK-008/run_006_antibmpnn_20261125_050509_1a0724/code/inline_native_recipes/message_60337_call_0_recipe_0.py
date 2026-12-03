from pathlib import Path
import csv, json, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
m=json.load(open(OUT/'metrics.json'))
def sh(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
# bundle ref & s02
for r in m['candidates']:
    if r['candidate_id'] in ('reference','s02'):
        print('BUNDLE',r['candidate_id'],'vh_sha',r['vh_sha12'],'vl_sha',r['vl_sha12'],'scfv_sha',r['scfv_sha12'],'n_mut',r['n_mutations'])
        print('  vh:',r['vh_seq'])
        print('  vl:',r['vl_seq'])
# run1 raw s02
def rcsv(p): return list(csv.DictReader(open(p)))
c1=rcsv(R1/'candidates.csv')
s02=next(x for x in c1 if x['candidate_id']=='cet_008_r1_s02')
print('\nRAW s02 vh sha',sh(s02['vh']),'vl sha',sh(s02['vl']),'scfv sha',sh(s02['scfv']))
print('  raw s02 vh:',s02['vh'])
print('  raw s02 vl:',s02['vl'])
print('  raw s02 scfv len',len(s02['scfv']))
# reference from run2 fasta
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
print('\nREF scfv len',len(refseq),'sha',sh(refseq))
print('  ref vh[:119] sha',sh(refseq[:119]),'vl[134:] sha',sh(refseq[134:]))
print('  ref==s02 scfv?',refseq==s02['scfv'])
