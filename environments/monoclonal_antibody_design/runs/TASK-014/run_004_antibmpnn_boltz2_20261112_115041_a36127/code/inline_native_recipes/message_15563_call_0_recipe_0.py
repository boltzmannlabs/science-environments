import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
defs = ds["$defs"]
print("--- measurement ---")
print(json.dumps(defs["measurement"], indent=None)[:700])
print()
print("--- evidenceArtifact ---")
print(json.dumps(defs["evidenceArtifact"], indent=None)[:700])