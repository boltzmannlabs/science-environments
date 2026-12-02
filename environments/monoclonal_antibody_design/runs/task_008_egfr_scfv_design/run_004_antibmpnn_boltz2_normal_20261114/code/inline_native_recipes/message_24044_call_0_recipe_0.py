import json
from anarci import run_anarci
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
summary={}
for name, seq in (('H', ref['vh']), ('L', ref['vl'])):
    res = run_anarci([(name, seq)], scheme='imgt', database='ALL')
    numbering, _, _ = res[1][0][0]
    fmap = {}  # file position (1-based, real residues only) -> IMGT number
    fpos = 0
    aas = []
    for (num, ins), aa in numbering:
        if aa == '-':
            continue
        fpos += 1
        fmap[fpos] = (num, ins, aa)
        aas.append(aa)
    assert ''.join(aas) == seq, 'sequence reconstruction mismatch'
    def imset(lo, hi):
        return sorted(p for p, (n, i, a) in fmap.items() if lo <= float(str(n).split('.')[0]) <= hi)
    cdrs = {'CDR1': imset(27, 38), 'CDR2': imset(56, 65), 'CDR3': imset(105, 117)}
    b = {'H': {'CDR1': (26, 33), 'CDR2': (51, 57), 'CDR3': (96, 108)},
         'L': {'CDR1': (27, 32), 'CDR2': (50, 52), 'CDR3': (89, 97)}}[name]
    print(f'== chain {name} (sequence reconstruction verified == input) ==')
    summary[name]={}
    for c, (lo, hi) in b.items():
        s = cdrs[c]
        ok = list(range(lo, hi+1)) == s
        summary[name][c] = {'builder_window': [lo, hi], 'anarci_imgt': s, 'exact': ok}
        print(f'  {c}: builder {lo}-{hi} | independent ANARCI-IMGT {s} => EXACT MATCH: {ok}')
json.dump(summary, open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_002/inputs/execution_records/raw/epitope_local_v1/mask_binding_proof.json','w'), indent=2)
print('proof saved: mask_binding_proof.json')
