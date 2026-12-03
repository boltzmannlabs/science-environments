import pandas as pd
NATIVE_VL="SALTQPASVSGSPGQSITISCTGTSSDVGSYNYVNWYQQHPGKAPKLMIYGVSKRPSGVSNRFSGSKSGNTASLTISGLQAEDEADYYCGTFAGGSYYGVFGGGTKLTVLW"
df=pd.read_csv('acvr2b_results/raw/antibmpnn_hcdr3_100/antibmpnn_results.csv')
vl=df.iloc[0]['light_chain']
print('native len',len(NATIVE_VL),'returned len',len(vl))
# where do they diverge
i=0
while i<min(len(vl),len(NATIVE_VL)) and vl[i]==NATIVE_VL[i]: i+=1
print('first divergence at',i)
print('native:',NATIVE_VL[max(0,i-5):i+8])
print('return :',vl[max(0,i-5):i+8])
print('tail native:',NATIVE_VL[-12:]); print('tail return:',vl[-12:])
print('returned is native minus one W near end? ', vl==NATIVE_VL.replace('LTVLW','LTVL',1) or vl==NATIVE_VL[:-1])
# is it native with position 110 removed?
for k in range(len(NATIVE_VL)):
    if NATIVE_VL[:k]+NATIVE_VL[k+1:]==vl:
        print('single deletion at native index',k,'residue',NATIVE_VL[k]); break
