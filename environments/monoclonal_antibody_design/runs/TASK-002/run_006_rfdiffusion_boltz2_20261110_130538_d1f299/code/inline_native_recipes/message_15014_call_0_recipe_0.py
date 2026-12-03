import json
from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/spillover/call_810AEPON6h8ZhwYDNTUakCil.txt')
outer=json.loads(p.read_text()); content=json.loads(outer['content'])
for k,v in content['tools'].items():
 desc=(v.get('description') or '').lower(); name=(v.get('display_name') or '').lower();
 if any(term in (k.lower()+' '+desc+' '+name) for term in ['boltz','structure prediction','tm align','ipsae','prodigy','numbering']):
  print('\n###',k, v.get('display_name'), v.get('status'))
  print(v.get('description'))
  print('props',list(v.get('request_schema',{}).get('properties',{})))
  print('schema',json.dumps(v.get('request_schema',{}),indent=2)[:5000])
  print('submission',v.get('submission'))
