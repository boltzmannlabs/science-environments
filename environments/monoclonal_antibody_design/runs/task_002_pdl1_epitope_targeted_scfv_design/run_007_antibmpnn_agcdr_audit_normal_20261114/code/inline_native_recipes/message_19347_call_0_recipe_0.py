import json
mask = json.load(open('inputs/cdr_mask.json'))
ref = mask['reference_scFv']
ag = ''
for line in open('inputs/trem2_construct.fasta'):
    if not line.startswith('>'): ag += line.strip()
# TREM2 construct from structure (chain A incl His-tag, 126 res) matches fasta minus tag? check
print('fasta ag len', len(ag))
print('scfv len', len(ref['scFv']))
json.dump({'antigen': ag, 'scfv': ref['scFv']}, open('/home/boltzmann10/.sci/cache/scratch/task002/task009_ref_payload.json','w'))
