import json

# Review the workflow portfolio + pre-declaration set in detail (WS record)
rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"
d = json.load(open(f"{rdir}/antibody-workflow-scientist-v2.json"))
for f in d["findings"]:
    print("="*80)
    print(f.get("finding_id"), "|", f.get("title", f.get("claim", ""))[:100])
    print(str(f.get("claim", ""))[:2200])
