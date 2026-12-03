import pandas as pd
df = pd.read_csv('/home/boltzmann10/.sci/cache/scratch/igdesign_genuine/data/Spesolimab-IL36R.csv')
pc = df[df['Method']=='Positive Control'].iloc[0]
for c in ['Target','Reference Ab','HCDR1','HCDR2','HCDR3','HCDR1 scRMSD (ABB2)','HCDR2 scRMSD (ABB2)','HCDR3 scRMSD (ABB2)','HCDR123 scRMSD (ABB2)','Fv scRMSD (ABB2)','HCDR1 scRMSD (ABB3)','HCDR2 scRMSD (ABB3)','HCDR3 scRMSD (ABB3)','HCDR123 scRMSD (ABB3)','Fv scRMSD (ABB3)','HCDR1 scRMSD (ABB3-LM)','HCDR2 scRMSD (ABB3-LM)','HCDR3 scRMSD (ABB3-LM)','HCDR123 scRMSD (ABB3-LM)','Fv scRMSD (ABB3-LM)','HCDR1 scRMSD (ESMFold)','HCDR2 scRMSD (ESMFold)','HCDR3 scRMSD (ESMFold)','HCDR123 scRMSD (ESMFold)','Fv scRMSD (ESMFold)']:
    print(f"{c}: {pc[c]}")
