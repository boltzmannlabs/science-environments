import json
p = f"results/$T/run_002_igdesign_reconstruction/run.json"
d = json.load(open(p))
target = "@src/inputs/Eculizumab-C5.csv (byte-identical copy of run_001 input; sha256 787d440681730f7b50cd4885324bc2ea3e0b14bddafbf67b4354d8e535b065ad)"
hits = []
def scan(v, path=""):
    if isinstance(v, dict):
        for k, x in v.items(): scan(x, f"{path}.{k}")
    elif isinstance(v, list):
        for i, x in enumerate(v): scan(x, f"{path}[{i}]")
    elif isinstance(v, str) and v.startswith("@src/inputs/Eculizumab-C5.csv"):
        hits.append((path, v))
scan(d)
print("hits:", json.dumps(hits, indent=1))
