from pathlib import Path
import hashlib, csv
R2=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation')
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
import json
m=json.load(open(OUT/'metrics.json'))
def sh(s): return hashlib.sha256(s.encode()).hexdigest()[:12]
# true reference from run2 fasta
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
bund_ref=next(r for r in m['candidates'] if r['candidate_id']=='reference')
s02=next(r for r in m['candidates'] if r['candidate_id']=='s02')
print('true ref  scfv sha:',sh(refseq))
print('bundle ref scfv sha:',bund_ref['scfv_sha12'])
print('s02       scfv sha:',s02['scfv_sha12'])
print('bundle ref seq == true ref?',bund_ref['scfv_seq']==refseq)
print('bundle ref seq == s02?',bund_ref['scfv_seq']==s02['scfv_seq'])
print('true ref VH:',refseq[:119])
print('true ref VL:',refseq[134:])
print('bundle ref VH:',bund_ref['vh_seq'])
# diffs true ref vs s02
print('\nDiff positions (true ref vs s02 scfv):')
d=[(i+1,a,b) for i,(a,b) in enumerate(zip(refseq,s02['scfv_seq'])) if a!=b]
print(len(d),d[:30])
