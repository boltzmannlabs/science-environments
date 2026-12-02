import json
p='/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
j=json.load(open(p))
txt=json.dumps(j)
import re
for term in ['hydrophob','stability-binding-ddg']:
    print(f"=== contexts for {term} ===")
    for m in list(re.finditer(term,txt,re.I))[:4]:
        print(' ...',txt[max(0,m.start()-200):m.end()+200].replace('\n',' ')[:400])
