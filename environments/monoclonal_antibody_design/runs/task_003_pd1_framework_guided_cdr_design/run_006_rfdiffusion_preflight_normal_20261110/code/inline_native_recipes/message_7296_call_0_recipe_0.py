import json
d=json.load(open('/home/boltzmann10/.sci/cache/scratch/4zqk.json'))
ids=d['rcsb_entry_container_identifiers']
print('polymer entities:', ids.get('polymer_entity_ids'))
print('title:', d['struct']['title'])
print('descriptor:', d['struct'].get('pdbx_descriptor'))
