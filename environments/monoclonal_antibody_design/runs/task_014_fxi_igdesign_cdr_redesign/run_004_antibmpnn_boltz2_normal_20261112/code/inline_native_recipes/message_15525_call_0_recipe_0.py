# Inspect the sub-schemas needed to build a conformant request (target, antibody, objective, constraints, evaluation, budget)
import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
req = json.load(open(f"{S}/monoclonal_reference/request.schema.json"))
for k in ("design_mode", "target", "antibody", "objective", "constraints", "evaluation", "budget", "knowledge_cutoff", "schema_version", "task_id"):
    v = req["properties"][k]
    print(f"--- {k} ---")
    print(json.dumps(v, indent=None)[:500])
    print()