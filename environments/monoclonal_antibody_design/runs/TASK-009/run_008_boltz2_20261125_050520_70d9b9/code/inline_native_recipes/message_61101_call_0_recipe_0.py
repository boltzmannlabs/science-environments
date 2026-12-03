import json, subprocess
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/result_review/reviewer_research_return.json"
d=json.load(open(p))
for f in d["findings"]:
    print(f.get("finding_id"),"|",f.get("basis"),"|",f.get("claim","")[:130])
    print("   affected",f.get("affected_stages"),"owner",f.get("owner"))
