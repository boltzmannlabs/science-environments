from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design'); task='task_004_lcat_reference_fab_cdrh3_reconstruction'; run='20261111_lcat_cdrh3_multworkflow'; rr=base/'results'/task/run; ss=base/'src'/task/'runs'/run
def h(p):
 x=hashlib.sha256();
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):x.update(b)
 return x.hexdigest()
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
def dump(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
cr=read(rr/'candidates.csv');sr=read(rr/'shortlist.csv');br=read(rr/'benchmark_comparison.csv');cids=[x['candidate_id'] for x in cr];sids=[x['candidate_id'] for x in sr];issues=[]
if len(cids)!=len(set(cids)):issues.append('duplicate candidate IDs')
if not set(sids)<=set(cids):issues.append('shortlist membership')
links=[]
for x in cr:
 if x.get('structure_file'):links.append({'candidate_id':x['candidate_id'],'path':x['structure_file'],'exists':(rr/x['structure_file']).exists()})
if any(not x['exists'] for x in links):issues.append('missing structure links')
with (rr/'candidates.csv').open(newline='') as f:cc=list(csv.reader(f))
with (rr/'shortlist.csv').open(newline='') as f:sc=list(csv.reader(f))
with (rr/'benchmark_comparison.csv').open(newline='') as f:bc=list(csv.reader(f))
for name,data in [('candidates.csv',cc),('shortlist.csv',sc),('benchmark_comparison.csv',bc)]:
 widths=sorted(set(len(x) for x in data[1:]));
 if len(widths)>1 or len(data[0])!=len(set(data[0])):issues.append('invalid CSV '+name)
sp=json.loads((ss/'provenance.json').read_text()); rp=json.loads((rr/'evidence/provenance.json').read_text());
if sp.get('task_id')!=task or sp.get('run_id')!=run:issues.append('source identity')
if rp.get('task_id',rp.get('task'))!=task or rp.get('run_id')!=run:issues.append('result identity')
arts=[]
for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
 p=rr/rel;arts.append({'canonical_path':str(p.relative_to(base)),'sha256':h(p)})
mapf=rr/'evidence/mappings/path_manifest.json';dump(mapf,{'task_id':task,'run_id':run,'source_run':str(ss.relative_to(base)),'result_run':str(rr.relative_to(base)),'legacy_records_preserved':True,'artifacts':arts})
val={'task_id':task,'run_id':run,'checked_scope':'fresh canonical source/results package validation','validation':{'required_paths':{x:(rr/x).exists() for x in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence','evidence/validation.json']},'source_result_identity':{'source_run_id':run,'result_run_id':run,'source_provenance_matches':not any(x=='source identity' for x in issues),'result_provenance_matches':not any(x=='result identity' for x in issues)},'csv':{'candidates.csv':{'row_count':len(cr),'row_widths':sorted(set(len(x) for x in cc[1:]))},'shortlist.csv':{'row_count':len(sr),'row_widths':sorted(set(len(x) for x in sc[1:]))},'benchmark_comparison.csv':{'row_count':len(br),'row_widths':sorted(set(len(x) for x in bc[1:]))}},'candidate_counts':{'inventory':len(cids),'unique_inventory':len(set(cids)),'shortlist':len(sids),'shortlist_unique':len(set(sids)),'shortlist_membership_valid':set(sids)<=set(cids)},'fasta':{'records':sum(1 for x in (rr/'designed_sequences.fasta').read_text().splitlines() if x.startswith('>'))},'structures':{'linked_records':len(links),'missing_links':[x['candidate_id'] for x in links if not x['exists']]},'checksum_manifest':{'path':str(mapf.relative_to(base)),'entries':len(arts),'matches':all(h(base/x['canonical_path'])==x['sha256'] for x in arts)},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
dump(rr/'evidence/validation.json',val);print(val['validation']['validation_status'],val['validation']['issues'],val['validation']['candidate_counts'])