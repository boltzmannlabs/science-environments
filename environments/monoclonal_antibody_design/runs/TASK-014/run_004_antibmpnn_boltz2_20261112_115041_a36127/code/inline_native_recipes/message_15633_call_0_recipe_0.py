import json
from jsonschema import Draft202012Validator
from referencing import Registry, Resource
B = "/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/config"
OUT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/benchmark_submission"
ds = json.load(open(f"{B}/shared/definitions.schema.json"))
URI = "https://schemas.science-environments.local/antibody_design/shared/definitions.schema.json"
reg = Registry().with_resource(URI, Resource.from_contents(ds))
for name, sf in (("request", "monoclonal_reference/request.schema.json"),
                 ("result", "monoclonal_reference/result.schema.json")):
    v = Draft202012Validator(json.load(open(f"{B}/{sf}")), registry=reg,
                             format_checker=Draft202012Validator.FORMAT_CHECKER)
    doc = json.load(open(f"{OUT}/{name}.json"))
    errs = list(v.iter_errors(doc))
    print(name, "schema errors:", len(errs))
ps = json.load(open(f"{B}/shared/protocol.schema.json"))
pv = Draft202012Validator(ps, format_checker=Draft202012Validator.FORMAT_CHECKER)
print("protocol schema errors:", len(list(pv.iter_errors(json.load(open(f"{OUT}/protocol.json"))))))
