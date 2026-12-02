import json
fixed=json.loads(open('run-artifacts/sn2_probe/antibmpnn_artifacts/fixed_pdbs.jsonl').read())
name=list(fixed.keys())[0]
for ch in ('H','L','A'):
    print(ch,'fixed positions n=',len(fixed[name][ch]),'max',max(fixed[name][ch]))
rows=[json.loads(l) for l in open('run-artifacts/sn2_probe/antibmpnn_artifacts/parsed_pdbs.jsonl')]
r=rows[0]
print('parsed L len:',len(r['seq_chain_L']))
print('parsed L tail:',r['seq_chain_L'][-8:])
print('parsed H len:',len(r['seq_chain_H']))
