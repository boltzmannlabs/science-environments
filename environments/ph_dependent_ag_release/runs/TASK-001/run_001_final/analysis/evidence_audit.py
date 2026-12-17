"""Read and index retained Task 001 logs and validation evidence, without rerunning."""
from pathlib import Path
import datetime,hashlib,json,re
B=Path('.');RUN='run_20261112_phland'
OUT=B/'runs/TASK-001'/RUN/'resume_audit_20261203'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
logs=[];validations=[]
roots=[B/'runs/TASK-001',B/'results/TASK-001'/RUN,B/'src/TASK-001'/RUN/'analysis']
roots.extend(p for p in (B/'src/TASK-001'/RUN/'tooling').iterdir() if p.is_dir() and p.name.startswith('experimental_'))
for root in roots:
 for p in sorted(root.rglob('*')):
  if not p.is_file():continue
  if p.suffix in ['.log','.out']:
   txt=p.read_text(errors='replace');lines=txt.splitlines()
   hits=[{'line':i+1,'text':line[:500]} for i,line in enumerate(lines) if re.search(r'Fatal error|Segmentation fault|Traceback|DIVERGED|nan detected|did not converge|converged to|Finished mdrun|vlimit exceeded|FAILED|ERROR:',line,re.I)]
   logs.append({'path':str(p),'sha256':sha(p),'bytes':p.stat().st_size,'lines_read':len(lines),'diagnostic_hit_count':len(hits),'first_hits':hits[:3],'last_hits':hits[-3:]})
  elif p.suffix=='.json' and (any(x in str(p) for x in ['software_validation','experimental_']) or any(x in p.name.lower() for x in ['verification','checkpoint','diagnostic','accepted'])):
   try:
    obj=json.loads(p.read_text());summary={k:v for k,v in obj.items() if isinstance(v,(str,bool,int,float,type(None))) and any(x in k.lower() for x in ['status','gate','pass','met','scope','error','production','cause','checkpoint'])} if isinstance(obj,dict) else {'type':type(obj).__name__}
    validations.append({'path':str(p),'sha256':sha(p),'parse_ok':True,'summary':summary})
   except Exception as e:validations.append({'path':str(p),'parse_ok':False,'error':str(e)})
manifest=json.loads((B/'config/tasks/TASK-001'/RUN/'run_manifest.json').read_text())
checks=[]
for name,h in manifest['artifact_sha256'].items():
 prefix=name.split('/')[0]
 if prefix in ['analysis','tooling']:p=B/'src/TASK-001'/RUN/name
 elif prefix=='equilibration':p=B/'results/TASK-001'/RUN/name
 elif name in ['protocol.json','run_manifest.json','input_manifest.json']:p=B/'config/tasks/TASK-001'/RUN/name
 elif name in ['report.md','metrics.json'] or ('/' not in name and name.endswith('.csv')):p=B/'results/TASK-001'/RUN/name
 else:p=B/'runs/TASK-001'/RUN/name
 checks.append({'historical_relative_path':name,'local_path':str(p),'expected_sha256':h,'actual_sha256':sha(p) if p.is_file() else None,'match':sha(p)==h if p.is_file() else False})
obj={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Retained local evidence only; no publication/reference outcomes or prior conversations read','log_count':len(logs),'logs':logs,'validation_record_count':len(validations),'validation_records':validations,'historical_manifest_checks':checks,'note':'Historical hash discrepancies are recorded without rewriting prior files; accepted equilibration has its separate 42/42 integrity audit.'}
(OUT/'evidence_audit.json').write_text(json.dumps(obj,indent=2)+'\n')
print(json.dumps({'logs_read':len(logs),'validation_records_read':len(validations),'historical_manifest_entries':len(checks),'historical_hash_mismatches':[v for v in checks if not v['match']],'output':str(OUT/'evidence_audit.json')},indent=2))
