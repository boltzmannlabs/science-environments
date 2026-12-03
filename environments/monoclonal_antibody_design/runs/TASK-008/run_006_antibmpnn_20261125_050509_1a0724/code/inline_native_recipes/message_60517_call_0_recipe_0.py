from sci_tools import terminal
import json
# Search canonical catalog for developability tool
p='/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json'
try:
    j=json.load(open(p))
    txt=json.dumps(j)
    for term in ['developab','aggregat','instabil','hydrophob','liabilit','stability-binding-ddg','SAP']:
        print(term, ':', txt.lower().count(term.lower()))
except Exception as e:
    print('catalog read error',e)
# local installed tools
out=terminal("whichProteinX=1; pip list 2>/dev/null | grep -iE 'developab|biopython|protein|antibody' | head -20")
print(out['output'])
