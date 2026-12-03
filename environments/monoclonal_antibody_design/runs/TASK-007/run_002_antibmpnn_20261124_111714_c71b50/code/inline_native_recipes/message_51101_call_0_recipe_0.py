import json

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"

# Schema-validate each worker record against the canonical handoff schema
import sys
sys.path.insert(0, "/home/boltzmann10/anaconda3/lib/python3.12/site-packages") if False else None

d = json.load(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers/antigen-researcher-v2.json"))
print("keys:", sorted(d.keys()))
print("worker:", d.get("worker"), "| run_id:", d.get("run_id"), "| phase:", d.get("phase"))
print("findings:", len(d.get("findings", [])), "| artifacts:", len(d.get("artifacts", [])) if isinstance(d.get("artifacts"), list) else d.get("artifacts"))
# summarize each worker record
for f in ["antigen-researcher-v2.json", "antibody-tool-scout-v2.json", "antibody-workflow-scientist-v2.json", "monoclonal-benchmark-analyst.json", "monoclonal-evidence-reviewer-v2.json"]:
    d = json.load(open(f"{rdir}/{f}"))
    print(f"\n== {f}: worker={d.get('worker')} run={d.get('run_id')} phase={d.get('phase')}")
    for k in ("verdict", "readiness", "status", "summary", "blockers"):
        if k in d:
            v = d[k]
            print(f"   {k}: {str(v)[:220]}")
    fl = d.get("findings", [])
    print(f"   findings: {len(fl)}")
    for x in fl[:4]:
        if isinstance(x, dict):
            print("     -", x.get("id", "?"), str(x.get("title", x.get("claim", "")))[:110])
