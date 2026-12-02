import json
path = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
d = json.load(open(path))
for name in ["CDR_Generator", "Antibody_Backbone_to_Sequence_Generation", "Antibody_Prediction", "agcdr_diff"]:
    t = d["tools"].get(name)
    if t:
        print("="*70)
        print("TOOL:", name)
        print("display:", t.get("display_name"))
        print("status:", t.get("status"))
        print("execution_blocked:", t.get("execution_blocked"))
        print("source:", t.get("source"))
        print("description:", t.get("description"))
        print("wire_job_name:", t.get("submission", {}).get("wire_job_name"))
        print("aliases:", t.get("aliases"))
        rs = t.get("request_schema", {})
        print("required:", rs.get("required"))
        props = rs.get("properties", {})
        for k,v in props.items():
            print(f"  prop {k}: type={v.get('type')} desc={str(v.get('description'))[:120]}")
