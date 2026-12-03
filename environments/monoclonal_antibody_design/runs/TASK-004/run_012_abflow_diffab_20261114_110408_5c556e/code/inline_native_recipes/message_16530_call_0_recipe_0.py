import csv, json
rows = list(csv.DictReader(open('candidates.csv')))
print('n candidates:', len(rows))
# H3 native (held out - only check positions 95-113 pattern from candidate heavy seqs)
ref = json.loads(open('../reference/native_5bv7.json').read())
nH, nL = ref['heavy_chain_seq'], ref['light_chain_seq']
import collections
same_h3_native = 0
fw_ok = all(r['heavy_sequence'][:95] == nH[:95] and r['heavy_sequence'][114:] == nH[114:] for r in rows)
l_ok = all(r['light_sequence'] == nL for r in rows)
print('framework (non-H3) identical to native in all:', fw_ok)
print('light chain identical in all:', l_ok)
h3s = [r['heavy_sequence'][95:114] for r in rows]
print('unique H3 count:', len(set(h3s)))
print('sample H3s:', h3s[:5])
print('native H3 (for leakage check only):', nH[95:114])
print('exact native copies:', sum(h == nH[95:114] for h in h3s))
lens = set(len(r['heavy_sequence']) for r in rows)
print('heavy lengths:', lens)
