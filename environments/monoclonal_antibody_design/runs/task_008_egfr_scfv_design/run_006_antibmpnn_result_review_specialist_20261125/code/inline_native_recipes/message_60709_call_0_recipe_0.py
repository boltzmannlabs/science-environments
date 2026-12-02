from pathlib import Path
import json, csv, hashlib
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
# internal consistency checks
m=json.load(open(OUT/'metrics.json')); e12=json.load(open(OUT/'e12_developability.json'))
rows=m['candidates']; ref=rows[0]; cands=rows[1:]
# check 1: six files
six=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','reference_comparison.csv','report.md']
print('1. six files:',all((OUT/f).exists() for f in six))
# check 2: s02 distinct from reference
s02=next(r for r in cands if r['candidate_id']=='s02')
print('2. s02 distinct:',ref['scfv_sha12']!=s02['scfv_sha12'],'| ref',ref['scfv_sha12'],'s02',s02['scfv_sha12'],'| s02 n_mut',s02['n_mutations'])
# check 3: 6 distinct candidates
print('3. distinct cands:',len({r['scfv_sha12'] for r in cands}),'all distinct from ref:',all(r['scfv_sha12']!=ref['scfv_sha12'] for r in cands))
# check 4: report s14 clash prose
report=open(OUT/'report.md').read()
print('4. report s14 clash:', 's14 has 1 such clash' in report, '| no false all-zero:', 'reference and five candidates' in report)
s14=next(r for r in cands if r['candidate_id']=='s14')
print('   s14 clash value:',s14['interface']['full_target_heavy_atom_clash_count_lt1.5A'])
# check 5: E12 executed
print('5. E12 unavailable empty:',m['unavailable_endpoints']==[],'| E12 profiles:',len(e12['profiles']),'| s02 pI matches run1:',round(e12['profiles']['s02']['pI'],10)==7.8840736663)
# check 6: reference_comparison has E12 rows
rc=list(csv.DictReader(open(OUT/'reference_comparison.csv')))
print('6. refcomp rows:',len(rc),'E12 rows:',sum(1 for r in rc if r['scope']=='matched E12 developability'))
# check 7: benchmark catalog separation
bc=open(OUT/'benchmark_comparison.csv').read()
print('7. catalog separation:', 'catalog' in bc.lower() and 'not executed' in bc.lower())
# check 8: shortlist eligibility
sl=list(csv.DictReader(open(OUT/'shortlist.csv')))
print('8. shortlist ranks:',[r['candidate_id'] for r in sl],'all eligible:',all(r['eligible']=='yes' for r in sl))
# check 9: no affinity claim
print('9. no affinity claim:', all(x not in report for x in ['improved binding','increased affinity','inhibition demonstrated']))
print('\nHashes:')
for f in six: print(' ',f,sh(OUT/f)[:16])
