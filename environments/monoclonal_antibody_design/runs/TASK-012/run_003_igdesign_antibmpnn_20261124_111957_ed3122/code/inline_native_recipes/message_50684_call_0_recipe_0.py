# embed_vh in evaluate_cells uses aar_v2.MASKS which is (a,b) inclusive; check the failure reason distribution
import sys, pandas as pd, json
sys.path.insert(0,'code')
import aar_v2, integrity_v2
NATIVE_VH=integrity_v2.NATIVE_VH
def embed(cdrs):
    vh=NATIVE_VH
    for r,(a,b) in aar_v2.MASKS.items():
        if r in cdrs and isinstance(cdrs[r],str) and cdrs[r]:
            if len(cdrs[r])!=b-a+1: return None
            vh=vh[:a]+cdrs[r]+vh[b:]
    return vh
df=pd.read_csv('acvr2b_results/raw/hcdr3_igdesign_100_v3.csv')
reasons={}
for i in range(len(df)):
    c=str(df.iloc[i]['hcdr3'])
    if len(c)!=8: reasons.setdefault('len_%d'%len(c),0); reasons['len_%d'%len(c)]+=1; continue
    vh=embed({'hcdr3':c})
    reasons.setdefault('ok' if vh else 'none',0); reasons['ok' if vh else 'none']+=1
print('sample hcdr3 lens:', sorted({len(str(x)) for x in df['hcdr3']}))
print(reasons)
