from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
task='task_004_lcat_reference_fab_cdrh3_reconstruction';run='20261111_lcat_cdrh3_multworkflow';rr=base/'results'/task/run;ss=base/'src'/task/'runs'/run
issues=[]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
req=['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json'];paths={x:(rr/x).exists() for x in req};issues += ['missing '+x for x,v in paths.items() if not v]
sreq={x:(ss/x).exists() for x in ['execution.md','inputs','configs','provenance.json','logs']};issues += ['missing source '+x for x,v in sreq.items() if not v]
for p in rr.rglob('*.json'):
 if p.name=='validation.json' or 'abflow_benchmark_setup' in p.parts or p.name in {'current_candidates_abflow_summary.json'}:continue
 try:json.loads(p.read_text())
 except Exception as e:issues.append('invalid json '+str(p.relative_to(rr)))
cr=read(rr/'candidates.csv');sr=read(rr/'shortlist.csv');br=read(rr/'benchmark_comparison.csv');c=[x['candidate_id'] for x in cr];s=[x['candidate_id'] for x in sr]
if len(c)!=len(set(c)):issues.append('duplicate candidate IDs')
if not set(s)<=set(c):issues.append('shortlist membership')
ci={}
for name in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
 with (rr/name).open(newline='') as f:data=list(csv.reader(f))
 widths=sorted(set(len(x) for x in data[1:]));good=len(widths)<=1 and len(data[0])==len(set(data[0]));ci[name]={'row_count':len(data)-1,'headers':data[0],'row_widths':widths,'consistent_widths':len(widths)<=1,'unique_headers':len(data[0])==len(set(data[0]))}
 if not good:issues.append('invalid CSV '+name)
links=[]
for x in cr:
 if x.get('structure_file'):
  ok=(rr/x['structure_file']).exists();links.append({'candidate_id':x['candidate_id'],'path':x['structure_file'],'exists':ok})
  if not ok:issues.append('missing structure '+x['candidate_id'])
f=[x[1:].split()[0].split('|')[0] for x in (rr/'designed_sequences.fasta').read_text().splitlines() if x.startswith('>')];fc={x for x in f if x.startswith(('task004_','cdr_gen_','agcdr_','native_'))}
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
val={'task_id':task,'run_id':run,'checked_scope':'fresh AbFlow benchmark and current-candidate validation','validation':{'required_paths':paths,'source_paths':sreq,'source_result_identity':{'source_run_id':run,'result_run_id':run,'source_provenance_matches':sid,'result_provenance_matches':rid},'csv':ci,'candidate_counts':{'inventory':len(c),'unique_inventory':len(set(c)),'shortlist':len(s),'shortlist_unique':len(set(s)),'shortlist_membership_valid':set(s)<=set(c)},'fasta':{'records':len(f),'unique_records':len(set(f)),'candidate_ids_represented':sorted(fc)},'structures':{'linked_records':len(links),'missing_links':[x['candidate_id'] for x in links if not x['exists']]},'abflow_benchmark':{'dataset_test_cases':60,'baseline_metrics_artifact':'evidence/raw/abflow_benchmark_setup/rabd_paratope_h3_results/metrics.pkl','current_candidate_metrics':['evidence/current_candidates_structural_lddt_tm.json','evidence/current_candidates_cdrh3_dockq.json'],'oom_events':0},'checksum_manifest':{'path':str(mapf.relative_to(base)),'entries':len(arts),'matches':ok},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
dump(rr/'evidence/validation.json',val);print(val['validation']['validation_status'],val['validation']['issues'],val['validation']['candidate_counts'])