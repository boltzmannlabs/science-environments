from pathlib import Path
import csv, json, re
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
def rcsv(p): return list(csv.DictReader(open(p)))
c1=rcsv(R1/'candidates.csv')
prop=json.loads((R1/'raw/property_analysis/output.json').read_text())
# true ref
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
CANON_CYS=json.load(open(ENV/'src/task_008_egfr_scfv_design/run_001_antibmpnn_matched/inputs/shared/reference.json'))['canonical_cys_scfv']
def nxst(s):
    return sorted(i+1 for i in range(len(s)-2) if s[i]=='N' and s[i+1]!='P' and s[i+2] in 'ST')
def liabilities(seq):
    from Bio.SeqUtils import IsoelectricPoint, molecular_weight
    seqs=seq.replace('*','')
    cys=[i+1 for i,a in enumerate(seq) if a=='C']
    noncanon=[c for c in cys if c not in CANON_CYS]
    return {'nxst_sequons':nxst(seq),'n_nxst':len(nxst(seq)),
            'noncanonical_cys':noncanon,'n_noncanonical_cys':len(noncanon)}
print('canonical cys positions:',CANON_CYS)
print('reference liabilities:',liabilities(refseq))
for sid in ['s02','s06','s08','s14','s15','s18']:
    e=f'cet_008_r1_{sid}'; r=next(x for x in c1 if x['candidate_id']==e)
    li=liabilities(r['scfv'])
    print(sid,'n_nxst=',li['n_nxst'],'nxst=',li['nxst_sequons'],'noncanon_cys=',li['noncanonical_cys'],'pI=',r['pI'],'MW=',r['MW_da'],'| recorded nxst_new=',repr(r['nxst_new']),'noncanon=',repr(r['noncanonical_cys']))
