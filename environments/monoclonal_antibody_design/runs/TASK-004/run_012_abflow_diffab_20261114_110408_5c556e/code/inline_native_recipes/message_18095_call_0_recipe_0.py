import csv, json
rows = list(csv.DictReader(open('antibmpnn_out/antibmpnn_results.csv')))
native = json.loads(open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.json').read())
vh_n, vl_n = native['heavy_chain_seq'], native['light_chain_seq']
vh = rows[0]['heavy_chain']
print('len designed:', len(vh), 'len native:', len(vh_n))
diffs = [i for i,(a,b) in enumerate(zip(vh, vh_n)) if a!=b]
print('diff positions (0-based):', diffs)
print('designed [95:114]:', vh[95:114])
vl = rows[0]['light_chain']
ld = [i for i,(a,b) in enumerate(zip(vl, vl_n)) if a!=b]
print('VL diffs:', ld[:10], 'count', len(ld))
