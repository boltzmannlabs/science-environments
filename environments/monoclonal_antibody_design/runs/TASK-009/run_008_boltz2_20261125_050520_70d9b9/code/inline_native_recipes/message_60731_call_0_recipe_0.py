import json
b="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/"
p=json.load(open(b+"execution_plan.json"))
print("PLAN keys",list(p.keys()))
print("workflows",json.dumps(p.get("workflows"))[:500])
print("endpoints",json.dumps(p.get("endpoints"))[:1500])
print("stages:")
for s in p["stages"]:
    print("  ",s["id"],"op=",s["operation"],"tool=",s.get("tool"),"kind=",s["kind"],"outputs=",s["outputs"],"req_ep=",s.get("required_endpoints"),"depends=",s.get("depends_on"))
print("\n=== S1 evidence ===")
print(json.dumps(json.load(open(b+"execution_evidence/S1_prepare_evidence.json")),indent=1)[:1200])
print("\n=== review receipt ===")
print(json.dumps(json.load(open(b+"review_receipt.json")),indent=1)[:1200])
