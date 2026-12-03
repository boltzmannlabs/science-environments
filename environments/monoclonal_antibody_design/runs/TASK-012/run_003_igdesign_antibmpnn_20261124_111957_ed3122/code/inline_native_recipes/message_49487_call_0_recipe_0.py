import json, hashlib, sys
sys.path.insert(0,'/home/boltzmann10/.sci/skills/monoclonal-research-handoffs/scripts')
from jsonschema import Draft202012Validator
schema=json.load(open('/home/boltzmann10/.sci/skills/monoclonal-research-handoffs/references/research-handoff.schema.json'))
import pathlib
d=json.load(open('research/records/monoclonal-evidence-reviewer-v2_record.json'))
errs=list(Draft202012Validator(schema).iter_errors(d))
print('schema_errors:',len(errs))
for e in errs[:5]: print(' -',e.message[:120])
# artifact hash check (what artifact_path does for others)
root=pathlib.Path('.').resolve()
for row in d['artifacts']:
    p=(root/row['path']).resolve()
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    print('artifact',row['path'].split('/')[-1],'hash_ok=',h==row['sha256'])
# finding ids unique
fids=[f.get('finding_id') for f in d['findings']]
print('findings:',len(fids),'unique:',len(set(fids)))
# child receipts all present on disk with matching hashes
for c in d.get('child_returns',[]):
    p=pathlib.Path(c['record_path']); h=hashlib.sha256(p.read_bytes()).hexdigest()
    print('child',c['worker'],'hash_ok=',h==c['sha256'])
