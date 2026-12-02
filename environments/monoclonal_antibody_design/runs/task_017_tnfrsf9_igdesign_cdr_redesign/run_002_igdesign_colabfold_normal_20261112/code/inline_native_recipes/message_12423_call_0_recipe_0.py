from sci_tools import terminal
out = terminal("""python3 - <<'EOF'
import pandas as pd
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv'
df=pd.read_csv(p)
print('rows:',len(df)); print('cols:',list(df.columns))
print(df.head(3).to_string())
s=df['hcdr3'].astype(str)
native='ARGYGIFDY'
exact=(s==native).sum()
print('exact native matches:',exact,'/',len(df))
# quick AAR
import numpy as np
m=np.mean([sum(a==b for a,b in zip(x,native)) for x in s])/len(native)
print('mean AAR: %.4f'%m)
best=max(s, key=lambda x: sum(a==b for a,b in zip(x,native)))
print('best seq:',best, 'matches:',sum(a==b for a,b in zip(best,native)),'/9')
EOF""")
print(out["output"][:2500])
