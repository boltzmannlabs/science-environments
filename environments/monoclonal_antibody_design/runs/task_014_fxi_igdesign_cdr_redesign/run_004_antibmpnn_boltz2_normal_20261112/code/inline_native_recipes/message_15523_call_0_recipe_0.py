# Re-read the request schema required keys + protocol schema required keys to build conformant docs
import json
S = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
req_schema = json.load(open(f"{S}/monoclonal_reference/request.schema.json"))
print("REQUEST required:", req_schema.get("required"))
print("top props:", list(req_schema["properties"].keys()))
ps = json.load(open(f"{S}/shared/protocol.schema.json"))
print("\nPROTOCOL required:", ps.get("required"))
print("protocol props:", list(ps["properties"].keys()))