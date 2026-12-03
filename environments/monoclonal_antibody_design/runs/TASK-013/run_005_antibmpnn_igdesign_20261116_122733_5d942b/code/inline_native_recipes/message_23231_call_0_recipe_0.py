import json
p = f"results/$T/run_002_igdesign_reconstruction/run.json"
d = json.load(open(p))
old = "@src/task_013_c5_igdesign_cdr_redesign/run_001_antibmpnn_matched/inputs/Eculizumab-C5.csv"
new = "@src/inputs/Eculizumab-C5.csv (byte-identical copy of run_001 input; sha256 787d440681730f7b50cd4885324bc2ea3e0b14bddafbf67b4354d8e535b065ad)"
found = False
def fix(v):
    global found
    if isinstance(v, str):
        if v == old: found = True; return new
        return v
    if isinstance(v, dict): return {k: fix(x) for k, x in v.items()}
    if isinstance(v, list): return [fix(x) for x in v]
    return v
d = fix(d)
assert found, "cross-run reference not found"
json.dump(d, open(p, "w"), indent=1)
print("run_002 benchmark_csv reference fixed to run-scoped identical copy")
