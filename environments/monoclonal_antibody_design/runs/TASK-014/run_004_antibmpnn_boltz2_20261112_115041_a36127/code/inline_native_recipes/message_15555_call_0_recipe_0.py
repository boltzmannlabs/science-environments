import json
from jsonschema import Draft202012Validator
ps = json.load(open("config/shared/protocol.schema.json"))
v = Draft202012Validator(ps, format_checker=Draft202012Validator.FORMAT_CHECKER)
p = json.load(open("/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/benchmark_submission/protocol.json"))
errs = sorted(v.iter_errors(p), key=lambda e: str(e.path))
for e in errs[:12]:
    print("ERR", list(e.path), "->", e.message[:180])
print("ERRORS:", len(errs))
