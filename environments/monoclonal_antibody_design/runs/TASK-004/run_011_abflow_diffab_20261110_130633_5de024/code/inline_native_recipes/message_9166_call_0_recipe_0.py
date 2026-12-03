from pathlib import Path
import csv,json
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def write(p,rows,fields):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
# active result provenance identity fixes
for task,run in [('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow')]:
 p=base/'results'/task/run/'evidence/provenance.json'; d=json.loads(p.read_text()); d['task_id']=task; d['run_id']=run; d['canonical_result_root']=f'results/{task}/{run}'; d['canonical_source_run']=f'src/{task}/runs/{run}'; dump(p,d)
# task 004 complete generated inventory
r=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow'; cur=read(r/'candidates.csv'); by={x['candidate_id']:x for x in cur}; gen=read(r/'candidates_all_generated.csv')
fields=[]
for x in cur+gen:
 for k in x:
  if k not in fields: fields.append(k)
for k in ['generation_status','generated_source','sample','pmnn_score','cdrh3_sequence']:
 if k not in fields: fields.append(k)
rows=[]
# reference control represented by the FASTA and evaluated reference structure
ref={k:'' for k in fields}; ref.update({'candidate_id':'native_5BV7','workflow':'reference control','selection_status':'reference_control','selection_reason':'Native 5BV7 LCAT/DENV-2 reference Fab; comparison control, not generated.','structure_file':'structures/reference_5BV7.pdb','generation_status':'reference_control','generated_source':'5BV7 reference','cdrh3_sequence':'AREGAAVRSFYYSYYGMDV'})
rows.append(ref)
seen={'native_5BV7'}
for g in gen:
 cid=g['candidate_id']; z={k:'' for k in fields}; z.update(by.get(cid,{})); z['candidate_id']=cid; z['workflow']=z.get('workflow') or 'ProteinMPNN+Boltz2 (open-source)'; z['generation_status']='generated_evaluated' if cid in by else 'generated_not_evaluated'; z['generated_source']='candidates_all_generated.csv'; z['sample']=g.get('sample',''); z['pmnn_score']=g.get('pmnn_score',''); z['cdrh3_sequence']=g.get('cdr',''); z['selection_status']=z.get('selection_status') or ('shortlisted' if g.get('shortlisted','').lower()=='true' else 'generated_not_evaluated'); z['selection_reason']=z.get('selection_reason') or 'Generated ProteinMPNN candidate; not structure-predicted in this run.'
 if cid in {'task004_sample1','task004_sample6','task004_sample9'}: z['structure_file']=f'structures/{cid}_complex.pdb'
 rows.append(z); seen.add(cid)
for cid,z0 in by.items():
 if cid not in seen:
  z={k:'' for k in fields};z.update(z0);z['generation_status']='generated_evaluated';z['generated_source']='retained Boltzmann workflow output'; rows.append(z);seen.add(cid)
write(r/'candidates.csv',rows,fields)
print('task004 inventory rows',len(rows),'unique',len({x['candidate_id'] for x in rows}))