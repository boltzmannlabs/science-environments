from sci_tools import terminal
out = terminal("""python3 - <<'EOF'
import json
d=json.load(open('/home/boltzmann10/.sci/cache/scratch/tnfrsf9/vhvl.json'))
vh=d['vh']
for cdr in ['GYSFSTYW','IYPGDSYT','ARGYGIFDY']:
    i=vh.find(cdr)
    print(cdr, 'at 1-based', i+1, '0-based', i)
# print region around 25-104 (0-based) to see what's there
print('0-based 20..110:', vh[20:110])
EOF""")
print(out["output"][:1500])
