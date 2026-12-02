import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
req = json.load(open(f"{S}/monoclonal_reference/request.schema.json"))
d = req.get("$defs", {}).get("antibody")
print("antibody def:", json.dumps(d, indent=None)[:700])
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
defs = ds["$defs"]
for k in ("target", "objective", "constraints", "evaluation", "budget"):
    print(f"\n--- {k} ---")
    print(json.dumps(defs[k], indent=None)[:700])