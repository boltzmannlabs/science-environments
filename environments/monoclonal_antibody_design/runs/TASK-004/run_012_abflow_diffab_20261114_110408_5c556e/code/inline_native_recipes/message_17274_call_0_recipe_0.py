import csv
new = list(csv.DictReader(open('gen_g30/candidates.csv')))
old = list(csv.DictReader(open('gen_g30_prev/candidates.csv')))
bad = [r['candidate_id'] for r in new if r['pmets'] in ('', None)]
print('new bad pmets:', bad)
same_seq = sum(a['heavy_sequence'] == b['heavy_sequence'] for a, b in zip(new, old))
print(f'sequence identity across regeneration: {same_seq}/32')
import collections
c = collections.Counter(r['heavy_sequence'][95:114] for r in new)
print('H3 mode distribution:', dict(c))
# check PDB coordinate reproducibility for one candidate pair
