import hashlib, json, csv
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
for f in ["result_review/independent_review.md","result_review/independent_review.json"]:
    p=ROOT/f
    print(f, "exists=",p.exists(), "sha256=",sha(p) if p.exists() else "N/A")
# Verify the review manifest referenced hashes still match bundle
man=json.load(open(ROOT/"review_manifest.json"))
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
mism=[]
for name,meta in man["files"].items():
    p=RES/name
    if not p.exists() or sha(p)!=meta["sha256"]: mism.append(name)
print("bundle hash mismatches:",mism)
print("results_sha256 current (recompute via ledger):")
