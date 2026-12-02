import json
from ANARCI import anarci
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
for name, seq in (('H', ref['vh']), ('L', ref['vl'])):
    res, _ = anarci([(name, seq)], scheme='imgt', assign_germline=False)
    numbering = res[0][0][0]
    m = {i: lab for i, (lab, aa) in enumerate(numbering, 1)}
    def labnum(lab):
        s = str(lab)
        try: return float(s.split('.')[0])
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
        print(f'  {c}: builder file window {lo}-{hi} vs ANARCI-IMGT {s} => exact match: {ok}')
    # what the ANARCI labels are at window edges for provenance
    print('  edge labels:', {i: m[i] for i in sorted(set(range(1, len(seq)+1)) & (set(range(24,36)) | set(range(49,60)) | set(range(95,110)))) if i in m} if name=='H' else '')
