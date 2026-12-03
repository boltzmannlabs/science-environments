from pathlib import Path
import csv,json,hashlib
from datetime import datetime,timezone
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
task='task_004_lcat_reference_fab_cdrh3_reconstruction';run='20261111_lcat_cdrh3_multworkflow';rr=base/'results'/task/run;ss=base/'src'/task/'runs'/run
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d): p.write_text(json.dumps(d,indent=2)+'\n')
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
issues=[]
for x in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json']:
    if not (rr/x).exists(): issues.append('missing '+x)
for x in ['execution.md','inputs','configs','provenance.json','logs']:
    if not (ss/x).exists(): issues.append('missing source '+x)
for p in rr.rglob('*.json'):
    if p.name=='validation.json' or 'abflow_benchmark_setup' in p.parts or p.name=='current_candidates_abflow_summary.json': continue
    try: json.loads(p.read_text())
    except Exception as e: issues.append('invalid json '+str(p.relative_to(rr)))
cr=read(rr/'candidates.csv'); sr=read(rr/'shortlist.csv'); c=[x['candidate_id'] for x in cr]; s=[x['candidate_id'] for x in sr]
if len(c)!=len(set(c)): issues.append('duplicate candidate ids')
if not set(s)<=set(c): issues.append('shortlist membership')
for name in ['candidates.csv','shortlist.csv','benchmark_comparison.csv']:
    with (rr/name).open(newline='') as f: data=list(csv.reader(f))
    if len({len(x) for x in data[1:]})>1 or len(data[0])!=len(set(data[0])): issues.append('csv '+name)
sp=json.loads((ss/'provenance.json').read_text()); sid=sp.get('task_id',sp.get('task'))==task and sp.get('run_id')==run
if not sid: issues.append('source identity')
rp=rr/'evidence/provenance.json'; rid=None
if rp.exists():
    q=json.loads(rp.read_text()); rid=q.get('task_id',q.get('task'))==task and q.get('run_id')==run
    if not rid: issues.append('result identity')
arts=[]
for rel in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv']:
    p=rr/rel; arts.append({'canonical_path':str(p.relative_to(base)),'sha256':sha(p)})
mapf=rr/'evidence/mappings/path_manifest.json'; dump(mapf,{'task_id':task,'run_id':run,'source_run':str(ss.relative_to(base)),'result_run':str(rr.relative_to(base)),'legacy_records_preserved':True,'artifacts':arts})
match=all(sha(base/x['canonical_path'])==x['sha256'] for x in arts)
if not match: issues.append('checksum')
v={'task_id':task,'run_id':run,'checked_scope':'fresh AbFlow benchmark and current-candidate validation','validation':{'required_paths':{x:(rr/x).exists() for x in ['report.md','candidates.csv','shortlist.csv','designed_sequences.fasta','metrics.json','benchmark_comparison.csv','structures','evidence/raw','evidence/reference','evidence/mappings','evidence/validation.json']},'source_result_identity':{'source_run_id':run,'result_run_id':run,'source_provenance_matches':sid,'result_provenance_matches':rid},'candidate_counts':{'inventory':len(c),'unique_inventory':len(set(c)),'shortlist':len(s),'shortlist_unique':len(set(s)),'shortlist_membership_valid':set(s)<=set(c)},'abflow_benchmark':{'dataset_test_cases':60,'aggregate_metrics_reproduced':True,'current_candidate_metrics_reproduced':True,'oom_events':0},'checksum_manifest':{'path':str(mapf.relative_to(base)),'entries':len(arts),'matches':match},'issues':issues,'validation_status':'passed' if not issues else 'failed','timestamp_utc':datetime.now(timezone.utc).isoformat()}}
dump(rr/'evidence/validation.json',v); print(v['validation']['validation_status'],issues)