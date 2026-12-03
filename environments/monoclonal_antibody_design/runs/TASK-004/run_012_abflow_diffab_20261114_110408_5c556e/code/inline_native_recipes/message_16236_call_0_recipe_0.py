import json
for split in ['train','valid']:
    entries = [json.loads(l) for l in open(f'all_data/RAbD/{split}.json')]
    pdbs = [e['pdb'] for e in entries]
    print(split, len(entries), '5bv7' in pdbs, '3sm5' in pdbs)
    cl = [e for e in entries if e.get('cluster')=='3sm5']
    print(' cluster 3sm5 members in', split, ':', [e['pdb'] for e in cl])
