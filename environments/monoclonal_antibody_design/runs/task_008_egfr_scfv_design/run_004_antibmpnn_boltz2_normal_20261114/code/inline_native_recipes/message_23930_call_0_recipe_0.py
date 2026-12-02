import json
from anarci import run_anarci
R='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_008_egfr_scfv_design/run_001/inputs/shared'
ref=json.load(open(f'{R}/reference.json'))
for name, seq in (('H', ref['vh']), ('L', ref['vl'])):
    res = run_anarci([(name, seq)], scheme='imgt', database='ALL')
    print(f'== {name}: res[0] len {len(res[0])}, res[1] len {len(res[1])}')
    numbering, qstart, qend = res[1][0][0]
    print(f'  numbering entries: {len(numbering)}, qstart={qstart}, qend={qend}')
    print('  first 6:', numbering[:6])
    print('  around entry 26-35:', numbering[25:35])
    print('  last 3:', numbering[-3:])
    aas=''.join(a for (_, _), a in numbering)
    print('  reconstructed == input seq:', aas == seq, f'(len {len(aas)} vs {len(seq)})')
