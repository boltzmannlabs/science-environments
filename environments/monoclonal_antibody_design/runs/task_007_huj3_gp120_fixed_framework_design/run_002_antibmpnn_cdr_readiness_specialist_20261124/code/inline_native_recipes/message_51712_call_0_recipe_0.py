import json

d = json.load(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/returns/research_return.json"))
c = d["consolidated"]
print("consolidated keys:", sorted(c.keys()) if isinstance(c, dict) else type(c))
print(json.dumps(c, indent=1)[:4000])
