
import json
with open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/file-input-contracts.v1.json') as f:
    fic = json.load(f)
# Look for igdesign
for key in fic:
    if 'igdesign' in key.lower():
        print(key, json.dumps(fic[key], indent=2))
# Also look for agcdr_diff
for key in fic:
    if 'agcdr' in key.lower() or 'anticdr' in key.lower():
        print(key, json.dumps(fic[key], indent=2))
# Also look for antibody_pdb_path
for key in fic:
    if 'antibody_pdb_path' in key.lower():
        print(key, json.dumps(fic[key], indent=2)[:500])
