import json
g30 = json.load(open('run_5bv7_abflow/gen_g30/metrics_per_candidate.json'))
one = json.load(open('run_5bv7_abflow/gen_1shot/metrics_per_candidate.json'))
print(type(g30), len(g30))
print(g30[0] if isinstance(g30, list) else list(g30)[:5])
