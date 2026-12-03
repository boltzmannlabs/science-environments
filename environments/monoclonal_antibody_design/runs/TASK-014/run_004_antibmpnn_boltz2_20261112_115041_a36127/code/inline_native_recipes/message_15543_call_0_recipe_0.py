import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ps = json.load(open(f"{S}/shared/protocol.schema.json"))
d = ps["$defs"]
print("rule keys:", json.dumps(d["rule"], indent=None)[:900])
print()
print("method:", json.dumps(d["method"], indent=None)[:900])