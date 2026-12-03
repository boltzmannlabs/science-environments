import json
p = '/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
d = json.load(open(p))
s = json.dumps(d)
import re
# search for esmfold mentions
for m in re.finditer(r'[Ee][Ss][Mm][Ff]old', s):
    start = max(0, m.start()-150)
    print(s[start:m.end()+150].replace('\\n',' '))
    print('---')
