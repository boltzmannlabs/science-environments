import json
from pathlib import Path
p=Path('/home/boltzmann10/.sci/cache/spillover/call_810AEPON6h8ZhwYDNTUakCil.txt')
s=p.read_text()
outer=json.loads(s)
content=json.loads(outer['content'])
print('tools', len(content['tools']))
for k,v in content['tools'].items():
    desc=(v.get('description') or '').lower()
    schema=v.get('request_schema',{})
    props=schema.get('properties',{})
    has_pdb=any('pdb' in (p.get('description','').lower()+name.lower()) for name,p in props.items())
    if has_pdb or 'structure quality' in desc or 'prodigy' in desc:
        print('\n',k, v.get('display_name'), v.get('status'), v.get('execution_blocked'))
        print('props', list(props))
        print('submission',v.get('submission'))
        print('desc',v.get('description'))
