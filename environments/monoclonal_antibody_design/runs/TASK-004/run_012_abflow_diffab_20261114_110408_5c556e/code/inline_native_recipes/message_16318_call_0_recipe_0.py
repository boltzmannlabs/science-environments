import json
absp = '/home/boltzmann10/lcat_task004/AbFlow/datasets/pdb/5bv7.pdb'
for name in ['run_5bv7_abflow/input/test_5bv7.json', 'run_5bv7_abflow/input/test_5bv7_xN.json']:
    lines = [json.loads(l) for l in open(name)]
    for e in lines:
        e['pdb_data_path'] = absp
    with open(name, 'w') as f:
        f.writelines(json.dumps(e) + '\n' for e in lines)
    print(name, 'rewritten', len(lines), 'entries')
