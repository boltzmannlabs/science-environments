import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
defs = ds["$defs"]
for k in ("artifact", "referenceAntibody", "targetConstruct", "epitopePolicy", "digest"):
    print(f"--- {k} ---")
    print(json.dumps(defs[k], indent=None)[:800])
    print()