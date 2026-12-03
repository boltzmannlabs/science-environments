import csv, json
row = list(csv.DictReader(open('run_5bv7_abflow/gen_mcdr_1shot/candidates.csv')))[0]
ref = json.loads(open('run_5bv7_abflow/reference/native_5bv7.json').read())
vh_d, vl_d = row['heavy_sequence'], row['light_sequence']
vh_n, vl_n = ref['heavy_chain_seq'], ref['light_chain_seq']
ch = [i+1 for i,(a,b) in enumerate(zip(vh_d,vh_n)) if a!=b]
cl = [i+1 for i,(a,b) in enumerate(zip(vl_d,vl_n)) if a!=b]
print('VH changed positions (1-based):', ch)
print('VL changed positions (1-based):', cl)
# IMGT CDR approx ranges on this numbering (H1 ~27-38, H2 ~56-65, H3 95-113; L1 ~27-38, L2 ~56-65, L3 ~105-107 on seq indices)
# The dataset entry is IMGT-numbered with gaps collapsed to seq positions; use authors' cdr definition from test.json entry if present
print('cdr field in native entry:', ref.get('cdr'))
