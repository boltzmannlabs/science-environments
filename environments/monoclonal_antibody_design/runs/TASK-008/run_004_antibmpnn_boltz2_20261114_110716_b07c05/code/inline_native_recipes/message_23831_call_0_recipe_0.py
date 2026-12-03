import json
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001'
epi=set(json.load(open(f'{R}/inputs/shared/epitope_1yy9.json'))['epitope_5a'])

def iface(path, ag_chain, ab_chains, cutoff=5.0):
    ag, ab = [], []
    for l in open(path):
        if l.startswith('ATOM'):
            ch = l[21]
            if ch == ag_chain: ag.append((ch, int(l[22:26]), float(l[30:38]), float(l[38:46]), float(l[46:54])))
            elif ch in ab_chains: ab.append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
    res = {}
    for ch, n, x, y, z in ag:
        for ax, ay, az in ab:
            if (x-ax)**2 + (y-ay)**2 + (z-az)**2 <= cutoff*cutoff:
                res.setdefault(n, 0); res[n] += 1
    return set(res), res

# 1) renumbered complex (antigen chain A 1..613)
s1, c1 = iface(f'{R}/inputs/shared/complex_hla.pdb', 'A', {'H','L'})
# 2) original 1YY9 numbering (EGFR = chain A? verify chains)
chains = set()
for l in open(f'{R}/inputs/1yy9.pdb'):
    if l.startswith('ATOM'): chains.add(l[21])
print('1yy9 chains:', sorted(chains))
ab_ch = {'H', 'I'} if 'H' in chains and 'I' in chains else ({'H','L'} if 'L' in chains else set())
s2, c2 = iface(f'{R}/inputs/1yy9.pdb', 'A', ab_ch)
print('interface from renumbered complex (file space):', len(s1), sorted(s1)[:6], '...')
print('interface from 1YY9 original (author space):   ', len(s2), sorted(s2)[:6], '...')
print('epitope_5a == renumbered-space interface:', epi == s1)
print('epitope_5a == 1YY9-author-space interface:', epi == s2)
print('epitope_5a size:', len(epi), '| s1 size:', len(s1), '| s2 size:', len(s2))
print('epi - s1:', sorted(epi - s1)[:10])
print('s1 - epi:', sorted(s1 - epi)[:10])
