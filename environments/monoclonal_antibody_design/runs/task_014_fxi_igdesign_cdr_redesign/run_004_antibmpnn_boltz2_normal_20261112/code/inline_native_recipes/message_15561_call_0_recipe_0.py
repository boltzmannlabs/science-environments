import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
defs = ds["$defs"]
for k in ("pairedRecord", "runProvenance", "resources"):
    print(f"--- {k} ---")
    print(json.dumps(defs[k], indent=None)[:1000])
    print()