import json, csv, re, hashlib
from pathlib import Path
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={
 'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2',
 'task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2',
 'task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow',
 'task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy',
}
def parse_fasta(p):
 rec=[]; name=None; seq=[]
 for line in p.read_text().splitlines():
  if line.startswith('>'):
   if name is not None: rec.append((name,''.join(seq)))
   name=line[1:].strip(); seq=[]
  elif line.strip(): seq.append(line.strip())
 if name is not None: rec.append((name,''.join(seq)))
 return rec
for tid,rid in tasks.items():
 s=R/'src'/tid; q=R/'results'/tid/rid
 print('\n===',tid,'===')
 print('source exists',s.exists(),'result exists',q.exists())
 print('required result', all((q/x).exists() for x in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence']))
 print('required evidence dirs',[(x,(q/'evidence'/x).exists()) for x in ['raw','reference','mappings']])
 run=s/'runs'/rid
 print('source run',run.exists(),'inputs/configs/logs',[(x,(run/x).exists()) for x in ['inputs','configs','logs']])
 for fn in ['provenance.json']:
  try: d=json.load(open(run/fn)); print('source provenance OK',d.get('run_id') or d.get('task_run_id'))
  except Exception as e: print('source provenance BAD',e)
 try:
  with open(q/'candidates.csv',newline='') as f: cr=list(csv.DictReader(f))
  with open(q/'shortlist.csv',newline='') as f: sr=list(csv.DictReader(f))
  ids=[x.get('candidate_id') for x in cr]; sids=[x.get('candidate_id') for x in sr]
  print('candidate rows',len(cr),'unique',len(set(ids)),'shortlist',len(sr),'shortlist unique',len(set(sids)),'membership',set(sids)<=set(ids))
  print('headers unique',len(cr[0])==len(set(cr[0])) if cr else None)
 except Exception as e: print('CSV BAD',e)
 try:
  rec=parse_fasta(q/'designed_sequences.fasta'); print('fasta records',len(rec),'headers unique',len({x[0] for x in rec}))
 except Exception as e: print('FASTA BAD',e)
 print('structures',len(list((q/'structures').iterdir())) if (q/'structures').exists() else 0)
 try: json.load(open(q/'metrics.json')); print('metrics OK')
 except Exception as e: print('metrics BAD',e)
 try: v=json.load(open(q/'evidence/validation.json')); print('validation status',v.get('validation_status') or v.get('validation',{}).get('validation_status'))
 except Exception as e: print('validation BAD',e)
