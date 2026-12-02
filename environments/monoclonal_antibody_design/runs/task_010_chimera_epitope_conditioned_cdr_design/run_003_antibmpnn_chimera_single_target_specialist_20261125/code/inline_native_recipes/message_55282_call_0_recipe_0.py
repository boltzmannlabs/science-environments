from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
plan=json.load(open(f"{ROOT}/.execution/plan_v1.json"))
print("=== plan endpoint definitions (ids) ===")
for e in plan["endpoints"]:
    print(e["id"], "|", e.get("control_id"), "|", e["definition"][:70])
print("\n=== w2s3 replacement spec ===")
d=json.load(open(f"{ROOT}/.execution/w2s3_replacement.json"))
print("id",d["id"],"depends_on",d.get("depends_on"),"outputs",[o["path"] for o in d["outputs"]],"req",d["required_endpoints"])
print("\n=== existing w2s3_evidence.json endpoints ===")
ev=json.load(open(f"{ROOT}/runs_w2/eval_v2/w2s3_evidence.json"))
print("outcome",ev.get("outcome"),"n_arts",len(ev.get("artifacts",[])))
print([e["id"] for e in ev.get("endpoints",[])])
