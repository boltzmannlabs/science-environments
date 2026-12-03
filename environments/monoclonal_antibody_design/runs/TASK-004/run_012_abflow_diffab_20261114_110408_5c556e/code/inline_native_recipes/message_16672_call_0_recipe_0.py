import csv
for run in ['gen_smoke', 'gen_1shot', 'gen_g30']:
    rows = list(csv.DictReader(open(f'run_5bv7_abflow/{run}/candidates.csv')))
    h3s = [r['heavy_sequence'][95:114] for r in rows]
    from collections import Counter
    c = Counter(h3s)
    print(run, len(rows), 'samples |', dict(c))
