import json
test = [json.loads(l) for l in open('all_data/RAbD/test.json')]
cl = [e for e in test if e.get('cluster')=='3sm5']
print('test size', len(test))
print('cluster 3sm5 in test:', [(e['pdb'], e['heavy_chain'], e['light_chain'], e['antigen_chains']) for e in cl])
e5 = [e for e in test if e['pdb']=='5bv7'][0]
print('5bv7 heavy len', len(e5['heavy_chain_seq']), 'light len', len(e5['light_chain_seq']), 'ag len', len(e5['antigen_seqs'][0]))
print('H3 pos', e5['cdrh3_pos'], 'len', len(e5['cdrh3_seq']))
