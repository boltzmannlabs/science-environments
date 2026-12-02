import json

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"
d = json.load(open(f"{rdir}/monoclonal-evidence-reviewer-v2.json"))
print("BLOCKERS:")
for b in d.get("blockers", []):
    print(json.dumps(b, indent=1)[:800])
print("\nNEXT ACTION:", str(d.get("next_action"))[:600])
