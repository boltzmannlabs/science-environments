import json
d = json.load(open('antibmpnn_out/antibmpnn_artifacts/antibody_domains.json'))
key = list(d.keys())[0]
print(json.dumps(d[key], indent=1)[:1500])
