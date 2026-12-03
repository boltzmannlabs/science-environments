import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
rs = json.load(open(f"{S}/monoclonal_reference/result.schema.json"))
for k in ("run_status", "stop_reason", "missing_requirements", "records", "shortlist", "assay_records", "provenance", "resources", "run_id", "sequence_scope"):
    print(f"--- {k} ---")
    print(json.dumps(rs["properties"][k], indent=None)[:600])
    print()