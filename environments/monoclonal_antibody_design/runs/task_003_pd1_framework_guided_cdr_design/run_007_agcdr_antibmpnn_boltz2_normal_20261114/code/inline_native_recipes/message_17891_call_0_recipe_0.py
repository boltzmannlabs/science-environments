import json, os
OUTW='/home/boltzmann10/.sci/workspace/outputs'
pool = json.load(open('runs/run_001/candidates/agcdr_pool.json'))
print('pool keys:', list(pool.keys()), 'n=', len(pool.get('pool', pool if isinstance(pool,list) else [])))
raw = json.load(open('runs/run_001/metrics_raw.json'))
for job, pairs in raw['boltz2'].items():
    print(job, {p: (m['iptm'], m['n_atom_contacts_lt5A'], len(m['interface_residues_pd1'])) for p, m in pairs.items()})
# check PD-1 residue numbering in one control and one candidate model
for tag, pair in [('H965_control','PD1:VH'), ('H965_control','[108, 113]'), ('cand_rank1','PD1:VH'), ('cand_rank2','PD1:VH')]:
    pdb = raw['boltz2'][tag][pair]['pdb']
    nums = {}
    for line in open(pdb):
        if line.startswith('ATOM'):
            ch, r = line[21], int(line[22:26])
            nums.setdefault(ch, []).append(r)
    print(tag, pair, os.path.basename(pdb), {c: (min(v), max(v), len(set(v))) for c, v in nums.items()})
print('props keys:', sorted(raw['properties'].keys()))
print('one prop row:', raw['properties'].get('cand_rank1'))
