import json
p = "results/task_013_c5_igdesign_cdr_redesign/run_002_igdesign_reconstruction/run.json"
d = json.load(open(p))
node = d["preparation"]["inputs"]
node["benchmark_csv"] = "@src/inputs/Eculizumab-C5.csv"
node["benchmark_csv_provenance"] = ("byte-identical copy of run_001_antibmpnn_matched/inputs/Eculizumab-C5.csv; "
    "sha256 787d440681730f7b50cd4885324bc2ea3e0b14bddafbf67b4354d8e535b065ad (released reference hash)")
json.dump(d, open(p, "w"), indent=1)
chk = json.load(open(p))
assert chk["preparation"]["inputs"]["benchmark_csv"] == "@src/inputs/Eculizumab-C5.csv"
assert "benchmark_csv_provenance" in chk["preparation"]["inputs"]
print("run_002 run.json: exact path string restored; provenance in adjacent field")
