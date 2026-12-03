import json
from jsonschema import Draft202012Validator
S = "config"
rs = json.load(open(f"{S}/monoclonal_reference/request.schema.json"))
store = {}
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
store["https://schemas.science-environments.local/antibody_design/shared/definitions.schema.json"] = ds
v = Draft202012Validator(rs, format_checker=Draft202012Validator.FORMAT_CHECKER)
req = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/benchmark_submission/request.json"))
errs = sorted(v.iter_errors(req), key=lambda e: e.path)
for e in errs[:10]:
    print("ERR", list(e.path), e.message[:200])
print("errors:", len(errs))
