import csv
rows=list(csv.DictReader(open('inputs/Bimagrumab-ACVR2B.csv')))
print("rows:",len(rows))
pc=[r for r in rows if r['Method']=='Positive Control']
print("positive control rows:",len(pc))
r=pc[0]
print("Target:",r['Target'],"RefAb:",r['Reference Ab'],"Method:",r['Method'],"HCDRs Designed:",repr(r['HCDRs Designed']))
for k in ['HCDR1','HCDR2','HCDR3']: print(k,r[k])
for pred in ['ABB2','ABB3','ABB3-LM','ESMFold']:
    print(pred, [r[f'HCDR{i} scRMSD ({pred})'] for i in (1,2,3)], 'HCDR123', r[f'HCDR123 scRMSD ({pred})'], 'Fv', r[f'Fv scRMSD ({pred})'])
# other methods present
from collections import Counter
print(Counter(x['Method'] for x in rows))
# HCDRs Designed values
print(Counter(x['HCDRs Designed'] for x in rows))
