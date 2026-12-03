import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
rs = json.load(open(f"{S}/monoclonal_reference/result.schema.json"))
print("RESULT required:", rs.get("required"))
print("props:", list(rs["properties"].keys()))
d = rs.get("$defs", {})
print("defs:", list(d.keys()))
for k in ("record", "shortlist"):
    if k in d:
        print(f"\n--- {k} ---")
        print(json.dumps(d[k], indent=None)[:800])