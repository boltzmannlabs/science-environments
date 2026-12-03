from sci_tools import terminal
out = terminal("""python3 - <<'EOF'
import csv
p='/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/data/Utomilumab-TNFRSF9.csv'
with open(p) as f:
    r=csv.reader(f); rows=list(r)
print('nrows:',len(rows)); print('header:'); [print(' ',c) for c in rows[0]]
print('--- row1 (first data row) ---')
for h,v in zip(rows[0],rows[1]): print(f'  {h}: {v}')
EOF""")
print(out["output"][:3000])
