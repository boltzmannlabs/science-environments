import json
from jsonschema import Draft202012Validator
from referencing import Registry, Resource
S = "config"
rs = json.load(open(f"{S}/monoclonal_reference/request.schema.json"))
ds = json.load(open(f"{S}/shared/definitions.schema.json"))
URI = "https://schemas.science-environments.local/antibody_design/shared/definitions.schema.json"
reg = Registry().with_resource(URI, Resource.from_contents(ds))
v = Draft202012Validator(rs, registry=reg, format_checker=Draft202012Validator.FORMAT_CHECKER)
req = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/benchmark_submission/request.json"))
errs = sorted(v.iter_errors(req), key=lambda e: str(e.path))
for e in errs[:15]:
    print("ERR", list(e.path), "->", e.message[:180])
print("ERRORS:", len(errs))
