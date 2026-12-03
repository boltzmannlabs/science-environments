# rules shape + method/rule defs in protocol.schema.json
import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ps = json.load(open(f"{S}/shared/protocol.schema.json"))
print("rules:", json.dumps(ps["properties"]["rules"], indent=None)[:900])
print()
print("methods:", json.dumps(ps["properties"]["methods"], indent=None)[:700])
print()
print("ranking:", json.dumps(ps["properties"]["ranking"], indent=None)[:400])
print()
print("protocol-level consts:", {k: v for k, v in ps["properties"].items() if "const" in v or "enum" in v})