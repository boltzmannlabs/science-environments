from pathlib import Path
import json, csv, hashlib
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
def rcsv(p): return list(csv.DictReader(open(p)))
def wjson(p,o): json.dump(o,open(p,'w'),indent=2)
def sha_s(s): return hashlib.sha256(s.encode()).hexdigest()[:12]

# TRUE reference sequence from run2 fasta (authoritative, matches PDBs)
cur=None; refseq=''
for line in open(R2/'sequences.fasta'):
    l=line.strip()
    if l.startswith('>reference_cetuximab_scFv'): cur='ref'
    elif cur=='ref' and not l.startswith('>'): refseq+=l
assert len(refseq)==241 and refseq[119:134]=='GGGGSGGGGSGGGGS'

c1=rcsv(R1/'candidates.csv'); m1=rcsv(R1/'metrics.csv'); m2=rcsv(R2/'metrics.csv')
missing=json.load(open(OUT/'missing_endpoint_metrics.json'))
ids=['s02','s06','s08','s14','s15','s18']
m1by={r['entity']:r for r in m1}; m2by={r['entity']:r for r in m2}
seqs={r['candidate_id']:r['scfv'] for r in c1}
# verify candidate structures match their recorded sequences
def pdbseq(p,chain='A'):
    from Bio.SeqUtils import seq1
    s=''
    for line in open(p):
        if line.startswith(('ATOM','HETATM')) and line[21]==chain and line[12:16].strip()=='CA':
            s+=seq1(line[17:20].strip())
    return s
for sid in ids:
    e=f'cet_008_r1_{sid}'
    st=pdbseq(R1/f'structures/{e}__scfv_egfr_boltz2.pdb')
    assert st==seqs[e], f'structure/seq mismatch {sid}'
print('all 6 candidate Boltz2 structures match recorded sequences')

# Build rows: candidate rows from run1/run2; reference row with TRUE sequence
rows=[]
for sid in ids:
    e=f'cet_008_r1_{sid}'; r=next(x for x in c1 if x['candidate_id']==e)
    rows.append({'candidate_id':sid,'parent':'reference_cetuximab_scFv','sample':r['sample'],
      'vh_seq':r['vh'],'vl_seq':r['vl'],'scfv_seq':r['scfv'],
      'vh_sha12':sha_s(r['vh']),'vl_sha12':sha_s(r['vl']),'scfv_sha12':r['sha256_12'],
      'n_mutations':int(r['n_mutations']),'mutations':r['mutations'],'cdr_recovery':float(r['cdr_recovery']),'full_recovery':float(r['full_recovery']),
      'antibmpnn_score':r['antibmpnn_score'],'nxst_new':r['nxst_new'],'noncanonical_cys':r['noncanonical_cys'],
      'boltz2_confidence_score':float(m1by[e]['confidence_score']),'boltz2_ptm':float(m1by[e]['ptm']),'boltz2_iptm':float(m1by[e]['iptm']),'boltz2_complex_plddt':float(m1by[e]['complex_plddt']),'boltz2_complex_iplddt':float(m1by[e]['complex_iplddt']),
      'esmfold_mean_plddt':float(m2by[e]['esmfold_mean_plddt']),'mpnn_score_own_backbone':float(m2by[e]['mpnn_score_own_backbone']),'pI':r['pI'],'MW_da':r['MW_da'],**missing[sid]})
refrow={'candidate_id':'reference','parent':'self','sample':'reference','vh_seq':refseq[:119],'vl_seq':refseq[134:241],'scfv_seq':refseq,
  'vh_sha12':sha_s(refseq[:119]),'vl_sha12':sha_s(refseq[134:241]),'scfv_sha12':sha_s(refseq),
  'n_mutations':0,'mutations':'none','cdr_recovery':1.0,'full_recovery':1.0,'antibmpnn_score':None,'nxst_new':'no','noncanonical_cys':'no',
  'boltz2_confidence_score':float(m1by['reference']['confidence_score']),'boltz2_ptm':float(m1by['reference']['ptm']),'boltz2_iptm':float(m1by['reference']['iptm']),'boltz2_complex_plddt':float(m1by['reference']['complex_plddt']),'boltz2_complex_iplddt':float(m1by['reference']['complex_iplddt']),
  'esmfold_mean_plddt':float(m2by['reference']['esmfold_mean_plddt']),'mpnn_score_own_backbone':float(m2by['reference']['mpnn_score_own_backbone']),'pI':None,'MW_da':None,**missing['reference']}
# verify s02 now distinct
assert refrow['scfv_sha12']!=next(r for r in rows if r['candidate_id']=='s02')['scfv_sha12']
assert len({r['scfv_sha12'] for r in rows})==6
print('true reference sha12:',refrow['scfv_sha12'],'| s02 sha12:',next(r for r in rows if r['candidate_id']=='s02')['scfv_sha12'])
print('6 candidates distinct + distinct from reference ✓')
wjson(OUT/'.rows_v2.json',[refrow]+rows)
