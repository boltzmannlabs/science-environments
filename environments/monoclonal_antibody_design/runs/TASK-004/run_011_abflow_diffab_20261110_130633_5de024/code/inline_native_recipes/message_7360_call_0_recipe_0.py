
import json
with open('/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json') as f:
    contracts = json.load(f)
tools = contracts['tools']
for name in ['igdesign', 'Antibody_Prediction', 'Boltz2', 'Multimer_Structure_Prediction', 'Protein_Structure_Prediction', 'stability-binding-ddg', 'tm_align', 'Antibody_Numbering', 'Prodigy']:
    t = tools.get(name, {})
    print(f"=== {name} ===")
    print("module:", t.get('module_id'))
    print("status:", t.get('status'))
    print("description:", t.get('description', '')[:300])
    schema = t.get('request_schema', {})
    props = schema.get('properties', {})
    print("required:", schema.get('required', []))
    print("fields:")
    for fname, fspec in props.items():
        kind = fspec.get('x-input-kind', '?')
        enum = fspec.get('enum', '')
        print(f"  {fname} [{kind}] {enum} :: {fspec.get('description','')[:120]}")
    print()
