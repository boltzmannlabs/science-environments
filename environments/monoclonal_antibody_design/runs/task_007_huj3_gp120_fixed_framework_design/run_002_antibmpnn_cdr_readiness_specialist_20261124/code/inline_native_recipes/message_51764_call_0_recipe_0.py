import json

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"
d = json.load(open(f"{rdir}/antibody-tool-scout-v2.json"))
for f in d["findings"]:
    print(f.get("finding_id", "?"), "|", str(f.get("claim", ""))[:500])
    print()
