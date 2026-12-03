import json
from anarci import run_anarci
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
for name, seq in (('H', ref['vh']), ('L', ref['vl'])):
    res = run_anarci([(name, seq)], scheme='imgt', database='ALL')
    numbering, qstart, qend = res[1][0][0]
    m = {i: (n, i2.strip()) for i, ((n, i2), a) in enumerate(numbering, 1)}
    def labnum(lab):
        try: return float(str(lab[0]).split('.')[0])
        except Exception: return None
    def imset(a, b):
        return {i for i, lab in m.items() if labnum(lab) is not None and a <= labnum(lab) <= b}
    cdrs = {'CDR1': imset(27, 38), 'CDR2': imset(56, 65), 'CDR3': imset(105, 117)}
    b = {'H': {'CDR1': (26, 33), 'CDR2': (51, 57), 'CDR3': (96, 108)},
         'L': {'CDR1': (27, 32), 'CDR2': (50, 52), 'CDR3': (89, 97)}}[name]
    print(f'== chain {name} ==')
    for c, (lo, hi) in b.items():
        s = sorted(cdrs[c])
        ok = set(range(lo, hi + 1)) == set(s)
        print(f'  {c}: builder window {lo}-{hi} vs independent ANARCI-IMGT {s} => exact: {ok}')
