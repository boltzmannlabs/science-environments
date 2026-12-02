import csv, json
rows = list(csv.DictReader(open('antibmpnn_out/antibmpnn_results.csv')))
native = json.loads(open('/home/boltzmann10/lcat_task004/run_5bv7_abflow/reference/native_5bv7.json').read())
vh_n, vl_n = native['heavy_chain_seq'], native['light_chain_seq']
ok_fw, h3s = 0, set()
for r in rows:
    vh, vl = r['heavy_chain'], r['light_chain']
    fw = vh[:95] == vh_n[:95] and vh[114:] == vh_n[114:]
    ok_fw += int(fw and vl == vl_n)
    h3s.add(vh[95:114])
print('framework+VL preserved:', ok_fw, '/ 32')
print('unique H3 designs:', len(h3s))
print('native copy present:', vh_n[95:114] in h3s)
best = max(h3s, key=lambda s: sum(a==b for a,b in zip(s, vh_n[95:114])))
print('closest H3:', best, '| identity:', sum(a==b for a,b in zip(best, vh_n[95:114])), '/19')
ident = [sum(a==b for a,b in zip(s, vh_n[95:114]))/19 for s in [r['heavy_sequence'][95:114] if 'heavy_sequence' in r else r['heavy_chain'][95:114] for r in rows]]
import statistics
print('AAR H3 across 32: mean', round(statistics.mean(ident),4), 'max', round(max(ident),4))
