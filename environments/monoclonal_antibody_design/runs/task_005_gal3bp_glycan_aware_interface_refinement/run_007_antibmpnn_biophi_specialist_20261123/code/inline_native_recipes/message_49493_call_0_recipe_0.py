import json, shutil, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"; RID = "run_003_antibmpnn_e1matched"
res = ENV/"results"/TID/RID
(res/"raw/seqq_v4").mkdir(parents=True, exist_ok=True)
shutil.copy(ROOT/"raw/seqq_v4/germline_calls.json", res/"raw/seqq_v4/germline_calls.json")
(res/"raw/tc04").mkdir(parents=True, exist_ok=True)
shutil.copy(ROOT/"raw/tc04/persistence_arrays.json", res/"raw/tc04/persistence_arrays.json")
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
edge = json.load(open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json"))
edge["deliverable_sha256_after_review_corrections"] = {p: sha(ROOT/p) for p in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]}
json.dump(edge, open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json","w"), indent=1)
shutil.copy(ROOT/"raw/ledger_edge_case_canonical_deliverables.json", res/"raw/ledger_edge_case_canonical_deliverables.json")
print(json.dumps(edge["deliverable_sha256_after_review_corrections"], indent=1))
# verify env copies match
for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]:
    assert sha(res/f) == sha(ROOT/"results"/f), f
print("environment copies verified identical")