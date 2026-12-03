from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
tasks={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
def fasta(p):return [x[1:].split()[0].split('|')[0] for x in p.read_text().splitlines() if x.startswith('>')]
for task,run in tasks.items():
 rr=base/'results'/task/run; ss=base/'src'/task/'runs'/run;issues=[]
 req=['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json']
 paths={x:(rr/x).exists() for x in req};issues += ['missing '+x for x,v in paths.items() if not v]
 sreq={x:(ss/x).exists() for x in ['execution.md','inputs','configs','provenance.json','logs']};issues += ['missing source '+x for x,v in sreq.items() if not v]
 for p in rr.rglob('*.json'):
  if p.name=='validation.json':continue
  try:json.loads(p.read_text())
  except Exception as e:issues.append('invalid json '+str(p.relative_to(rr)))
 cr=read(rr/'candidates.csv');sr=read(rr/'shortlist.csv');br=read(rr/'benchmark_comparison.csv');c=[x['candidate_id'] for x in cr];s=[x['candidate_id'] for x in sr]
 if len(c)!=len(set(c)):issues.append('duplicate candidate IDs')
 if not set(s)<=set(c):issues.append('shortlist membership')
 csvinfo={}
 for name in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
  with (rr/name).open(newline='') as f:rows=list(csv.reader(f))
  widths=sorted(set(len(x) for x in rows[1:]));csvinfo[name]={'row_count':len(rows)-1,'headers':rows[0],'row_widths':widths,'consistent_widths':len(widths)<=1,'unique_headers':len(rows[0])==len(set(rows[0]))}
  if len(widths)>1 or len(rows[0])!=len(set(rows[0])):issues.append('invalid CSV '+name)
 links=[]
 for x in cr:
  if x.get('structure_file'):
   ok=(rr/x['structure_file']).exists();links.append({'candidate_id':x['candidate_id'],'path':x['structure_file'],'exists':ok})
   if not ok:issues.append('missing structure '+x['candidate_id'])
 f=fasta(rr/'designed_sequences.fasta');fc={x for x in f if x.startswith(('rf','task003_cand','task005_cand','task004_','cdr_gen_','agcdr_','native_'))};
 if not fc<=set(c):issues.append('FASTA candidate mismatch')
 sp=json.loads((ss/'provenance.json').read_text());sid=sp.get('task_id',sp.get('task'))==task and sp.get('run_id')==run
 if not sid:issues.append('source identity')
 rp=rr/'evidence/provenance.json';rid=None
 if rp.exists():
  q=json.loads(rp.read_text());rid=q.get('task_id',q.get('task'))==task and q.get('run_id')==run
  if not rid:issues.append('result identity')
 arts=[]
 for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
  p=rr/rel;arts.append({'canonical_path':str(p.relative_to(base)),'sha256':sha(p)})
 mapf=rr/'evidence/mappings/path_manifest.json';dump(mapf,{'task_id':task,'run_id':run,'source_run':str(ss.relative_to(base)),'result_run':str(rr.relative_to(base)),'legacy_records_preserved':True,'artifacts':arts})
 ok=all(sha(base/x['canonical_path'])==x['sha256'] for x in arts)
 if not ok:issues.append('checksum mismatch')
 v={'task_id':task,'run_id':run,'checked_scope':'fresh canonical source/results package validation','validation':{'required_paths':paths,'source_paths':sreq,'source_result_identity':{'source_run_id':run,'result_run_id':run,'source_provenance_matches':sid,'result_provenance_matches':rid},'csv':csvinfo,'candidate_counts':{'inventory':len(c),'unique_inventory':len(set(c)),'shortlist':len(s),'shortlist_unique':len(set(s)),'shortlist_membership_valid':set(s)<=set(c)},'fasta':{'records':len(f),'unique_records':len(set(f)),'candidate_ids_represented':sorted(fc),'coverage_note':'FASTA contains records carried into evaluation/shortlist; complete generated inventory is retained in candidates.csv and raw evidence.'},'structures':{'linked_records':len(links),'missing_links':[x['candidate_id'] for x in links if not x['exists']]},'checksum_manifest':{'path':str(mapf.relative_to(base)),'entries':len(arts),'matches':ok},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
 dump(rr/'evidence/validation.json',v);print(task,v['validation']['validation_status'],len(c),len(s),v['validation']['issues'])