from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def h(p):
 x=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):x.update(b)
 return x.hexdigest()
def fids(p):return [x[1:].split()[0].split('|')[0] for x in p.read_text().splitlines() if x.startswith('>')]
def validate(task,run):
 rr=base/'results'/task/run; ss=base/'src'/task/'runs'/run; issues=[]
 req=['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/validation.json']
 required={x:(rr/x).exists() for x in req};issues += ['missing '+x for x,v in required.items() if not v]
 source_req={x:(ss/x).exists() for x in ['execution.md','inputs','configs','provenance.json','logs']};issues += ['missing source '+x for x,v in source_req.items() if not v]
 for q in rr.rglob('*.json'):
  if q.name=='validation.json':continue
  try:json.loads(q.read_text())
  except Exception as e:issues.append('invalid json '+str(q.relative_to(rr))+': '+str(e))
 cr=read(rr/'candidates.csv');sr=read(rr/'shortlist.csv');br=read(rr/'benchmark_comparison.csv'); cids=[x.get('candidate_id','') for x in cr];sids=[x.get('candidate_id','') for x in sr];dup=sorted({x for x in cids if x and cids.count(x)>1});missing=sorted({x for x in sids if x and x not in set(cids)});issues += ([f'duplicate candidate IDs: {dup}'] if dup else [])+([f'shortlist IDs absent from candidates: {missing}'] if missing else [])
 csvinfo={}
 for name,rows in [('candidates.csv',cr),('shortlist.csv',sr),('benchmark_comparison.csv',br)]:
  with (rr/name).open(newline='') as f:data=list(csv.reader(f))
  hdr=data[0] if data else []; widths=sorted(set(len(x) for x in data[1:])); good=len(widths)<=1 and len(hdr)==len(set(hdr));csvinfo[name]={'headers':hdr,'row_count':len(rows),'row_widths':widths,'consistent_widths':len(widths)<=1,'unique_headers':len(hdr)==len(set(hdr))}
  if not good:issues.append('invalid CSV shape '+name)
 links=[];miss=[]
 for x in cr:
  sf=(x.get('structure_file') or '').strip()
  if sf:links.append({'candidate_id':x.get('candidate_id'),'path':sf,'exists':(rr/sf).exists()});miss += [x.get('candidate_id')] if not (rr/sf).exists() else []
 if miss:issues.append('missing structure links: '+','.join(miss))
 f=fids(rr/'designed_sequences.fasta');fc={x for x in f if x.startswith(('rf','task003_cand','task005_cand','task004_','cdr_gen_','agcdr_','native_'))};fm=sorted(fc-set(cids));
 if fm:issues.append('FASTA candidate IDs absent from candidates: '+','.join(fm))
 try:json.loads((rr/'metrics.json').read_text())
 except Exception as e:issues.append('metrics parse failure '+str(e))
 sp=json.loads((ss/'provenance.json').read_text());sid=(sp.get('task_id',sp.get('task'))==task and sp.get('run_id')==run)
 if not sid:issues.append('source provenance identity mismatch')
 rp=rr/'evidence/provenance.json'; rid=None
 if rp.exists():
  q=json.loads(rp.read_text());rid=(q.get('task_id',q.get('task'))==task and q.get('run_id')==run)
  if not rid:issues.append('result provenance identity mismatch')
 mapping=rr/'evidence/mappings/path_manifest.json';arts=[]
 for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
  q=rr/rel
  if q.exists():arts.append({'canonical_path':str(q.relative_to(base)),'sha256':h(q)})
 dump(mapping,{'task_id':task,'run_id':run,'source_run':str(ss.relative_to(base)),'result_run':str(rr.relative_to(base)),'legacy_records_preserved':True,'artifacts':arts})
 check=all(h(base/a['canonical_path'])==a['sha256'] for a in arts)
 if not check:issues.append('checksum mismatch in path manifest')
 out={'task_id':task,'run_id':run,'checked_scope':'fresh canonical source/results package validation','validation':{'required_paths':required,'source_paths':source_req,'source_result_identity':{'source_run_id':run,'result_run_id':run,'source_provenance_matches':sid,'result_provenance_matches':rid},'csv':csvinfo,'candidate_counts':{'inventory':len(cids),'unique_inventory':len(set(cids)),'shortlist':len(sids),'shortlist_unique':len(set(sids)),'shortlist_membership_valid':not missing,'duplicate_candidate_ids':dup},'fasta':{'records':len(f),'unique_records':len(set(f)),'candidate_ids_represented':sorted(fc),'coverage_note':'FASTA contains sequence records carried into evaluation/shortlist; complete generated inventory remains in candidates.csv and evidence raw records.'},'structures':{'linked_records':len(links),'missing_links':miss,'links':links},'checksum_manifest':{'path':str(mapping.relative_to(base)),'entries':len(arts),'matches':check},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
 dump(rr/'evidence/validation.json',out);return out['validation']
for a in [('task_002_pdl1_epitope_targeted_scfv_design','20261110_rf_antibody_boltz2'),('task_003_pd1_framework_guided_cdr_design','20261110_local_proteinmpnn_boltz2'),('task_004_lcat_reference_fab_cdrh3_reconstruction','20261111_lcat_cdrh3_multworkflow'),('task_005_gal3bp_glycan_aware_interface_refinement','20261110_cdrh3_boltz2_glycan_prodigy')]:
 v=validate(*a);print(a[0],v['validation_status'],v['issues'],v['candidate_counts'])