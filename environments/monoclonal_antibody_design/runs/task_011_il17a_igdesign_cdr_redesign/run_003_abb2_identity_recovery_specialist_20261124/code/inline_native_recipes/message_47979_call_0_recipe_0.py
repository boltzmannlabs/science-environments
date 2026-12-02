# verify counts + length uniformity before validating
import csv
for f,exp in [("results/raw/igdesign_hcdr3_1shot.csv",1),("results/raw/igdesign_hcdr3_100.csv",100)]:
    rows=list(csv.DictReader(open(f)))
    assert len(rows)==exp, (f,len(rows))
    assert all(len(r['hcdr3'])==16 for r in rows), f
    assert all(set(r['hcdr3'])<=set('ACDEFGHIKLMNPQRSTVWY') for r in rows)
    print(f,"OK",len(rows))
