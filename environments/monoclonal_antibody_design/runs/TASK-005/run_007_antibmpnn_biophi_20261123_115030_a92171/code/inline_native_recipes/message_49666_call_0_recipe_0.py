import json, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"; RID = "run_003_antibmpnn_e1matched"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# env copies identical to canonical
res = ENV/"results"/TID/RID
ok = all(sha(res/f) == sha(ROOT/"results"/f) for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"])
print("environment deliverables identical:", ok)
# update the edge-case note final state (task closed)
note = json.load(open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json"))
note["final_state"] = "RESOLVED 2026-11-24: canonical deliverables registered via the documented ledger route (versioned v2 registration -> invalidate (registration-chain step only, bytes unchanged) -> archive-route v3 with canonical paths; archive copies in .execution/history/). check-complete: complete=true with no reasons. Final independent review recorded (monoclonal-evidence-reviewer-v2 sa-0-1e00cc79, accept_with_notes after corrections applied)."
json.dump(note, open(ROOT/"raw/ledger_edge_case_canonical_deliverables.json","w"), indent=1)
shutil.copy(ROOT/"raw/ledger_edge_case_canonical_deliverables.json", res/"raw/ledger_edge_case_canonical_deliverables.json")
# final listing
print("\nENV package:")
for p in sorted((ENV/f"configs/{TID}").glob(f"{RID}.json")): print(" ", p.relative_to(ENV))
for p in sorted((ENV/f"src/{TID}/{RID}").iterdir()): print("  src/", p.name)
for p in sorted(res.iterdir()): print("  results/", p.name)
print("\ncomparison.md run_003 section present:", "run_003" in (ENV/"benchmark/monoclonal_antibody_design"/TID/"comparison.md").read_text())