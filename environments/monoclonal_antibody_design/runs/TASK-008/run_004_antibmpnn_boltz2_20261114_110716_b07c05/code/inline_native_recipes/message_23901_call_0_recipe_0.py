import json, subprocess, tempfile, os
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
vh=ref['sequences']['vh']; vl=ref['sequences']['vl']
print('VH len', len(vh), 'VL len', len(vl))
from ANARCI import anarci
# ANARCI IMGT numbering; my files are numbered 1..n sequentially == sequence order
for name, seq in (('H', vh), ('L', vl)):
    res, _ = anarci([(name, seq)], scheme='imgt', assign_germline=False)
    numbering = res[0][0][0]  # list of (imgt_label, aa)
    # map: file position i (1-based) -> IMGT label
    m = {}
    for i, (lab, aa) in enumerate(numbering, 1):
        m[i] = lab
    # IMGT CDR definitions
    def imset(a, b):
        s = set()
        for i, lab in m.items():
            try:
                v = float(lab if isinstance(lab, (int, float)) else str(lab).split('.')[0])
            except Exception:
                continue
            av = float(str(a).split('.')[0]); bv = float(str(b).split('.')[0])
            if av <= v <= bv:
                s.add(i)
        return s
    cdrs = {
        'CDR1 (IMGT 27-38)': imset(27, 38),
        'CDR2 (IMGT 56-65)': imset(56, 65),
        'CDR3 (IMGT 105-117)': imset(105, 117),
    }
    print(f'== chain {name} (file numbering 1..{len(seq)}) ==')
    for k, s in cdrs.items():
        print(f'  {k}: file {sorted(s)}')
    # builder windows
    b = {'H': {'CDR1': range(26,34), 'CDR2': range(51,58), 'CDR3': range(96,109)},
         'L': {'CDR1': range(27,33), 'CDR2': range(50,53), 'CDR3': range(89,98)}}[name]
    for c, rng in b.items():
        s = cdrs[[k for k in cdrs if k.startswith(c)][0]]
        print(f'  builder {c} {rng.start}-{rng.stop-1} == ANARCI IMGT set: {set(rng) == s} (anarci={sorted(s)})')
