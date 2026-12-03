import json
m = json.load(open('run_5bv7_abflow/gen_mcdr_1shot/metrics_per_candidate.json'))[0]
for k in ['AAR H3','CAAR H3','RMSD(CA) CDRH3','RMSD(CA) CDRH3 aligned','RMSD(CA) aligned','TMscore','LDDT','DockQ']:
    print(f'{k:26s}', round(m[k],4))
# multi-CDR framework check: how much of VH/VL outside H3 changed?
import csv
row = list(csv.DictReader(open('run_5bv7_abflow/gen_mcdr_1shot/candidates.csv')))[0]
ref = json.loads(open('run_5bv7_abflow/reference/native_5bv7.json').read())
vh_d, vl_d, vh_n, vl_n = row['heavy_sequence'], row['light_sequence'], ref['heavy_chain_seq'], ref['light_chain_seq']
print('\nVH designed len', len(vh_d), 'native', len(vh_n), '| identity outside 95-113:',
      sum(a==b for a,b in zip(vh_d[:95], vh_n[:95])) + sum(a==b for a,b in zip(vh_d[114:], vh_n[114:])), '/', 95+len(vh_n)-114)
print('VL identity full:', sum(a==b for a,b in zip(vl_d, vl_n)), '/', len(vl_n))
print('H3 designed:', vh_d[95:114], '| native:', vh_n[95:114])
