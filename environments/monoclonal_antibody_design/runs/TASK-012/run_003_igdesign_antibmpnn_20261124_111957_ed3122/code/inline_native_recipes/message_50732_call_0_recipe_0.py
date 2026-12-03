# Inspect FASTA fully: does it carry both chains? First record = native, then 100 samples?
import glob
f=glob.glob('acvr2b_results/raw/antibmpnn_hcdr3_100/antibmpnn_artifacts/model_output/seqs/*.fa')[0]
recs=[]
name=None
for line in open(f):
    line=line.strip()
    if line.startswith('>'): name=line[1:]; recs.append([name,''])
    elif recs: recs[-1][1]+=line
print('n records:',len(recs))
NATIVE_VH="VQLVQSGAEVKKPGASVKVSCKASGYTFTSSYINWVRQAPGQGLEWMGTINPVSGSTSYAQKFQGRVTMTRDTSISTAYMELSRLRSDDTAVYYCARGGWFDYWGQGTLVTVS"
nativelike=0
for n,s in recs:
    if s==NATIVE_VH: nativelike+=1
print('records equal to native VH:',nativelike)
print('first header:',recs[0][0][:80])
print('sample headers:',[recs[i][0][:60] for i in (1,2)])
print('lengths set:',sorted({len(s) for _,s in recs}))
# CDR3 diversity in samples
hcdr3s=[s[95:103] for n,s in recs[1:]]
print('distinct HCDR3 in samples:',len(set(hcdr3s)),'of',len(hcdr3s))
