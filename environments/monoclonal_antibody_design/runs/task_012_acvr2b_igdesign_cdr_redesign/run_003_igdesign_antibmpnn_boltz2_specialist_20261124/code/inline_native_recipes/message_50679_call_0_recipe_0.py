# why are IgDesign hcdr3 samples all rejected? inspect one
import sys, pandas as pd
sys.path.insert(0,'code')
import integrity_v2, aar_v2
df=pd.read_csv('acvr2b_results/raw/hcdr3_igdesign_100_v3.csv')
print(df.iloc[0]['hcdr3'], type(df.iloc[0]['hcdr3']))
c=str(df.iloc[0]['hcdr3'])
vh=integrity_v2.NATIVE_VH[:95]+c+integrity_v2.NATIVE_VH[103:]
chk=integrity_v2.check_sample(vh, integrity_v2.NATIVE_VL)
print('chk:',chk)
print('native fw[95:103]:', integrity_v2.NATIVE_VH[95:103])
