import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ps = json.load(open(f"{S}/shared/protocol.schema.json"))
d = ps["$defs"]
print("artifact def:", json.dumps(d["artifact"], indent=None)[:400])
print()
print("evaluator_revision/knowledge_cutoff/protocol_id/task_id:", {k: ps["properties"][k] for k in ("evaluator_revision", "knowledge_cutoff", "protocol_id", "task_id")})