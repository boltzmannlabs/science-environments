# Final compliance sweep against monoclonal.md §3/§4/§6
import json, os, hashlib
ok=[]; bad=[]
def chk(cond, msg):
    (ok if cond else bad).append(msg)
base="."
cfg_path="configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
cfg=json.load(open(cfg_path))
chk(all(k in cfg for k in ("task_id","run_id","workflow_id","status","lineage","task_requirements","input_inventory","workflow_plan","stages","artifact_links","completion_summary")), "config §3 required fields")
chk(all(k in c for s in cfg["stages"] for c in s["tool_calls"] for k in ("call_id","tool","purpose","source")), "stages tool_call identity fields")
src="src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
chk(os.path.exists(f"{src}/workflow.md"), "workflow.md")
chk(os.path.exists(f"{src}/run.yaml"), "run.yaml")
chk(os.path.exists(f"{src}/logs/agent_scientist_log.md"), "agent log")
chk(os.path.exists(f"{src}/logs/execution_summary.md"), "execution summary")
res="results/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
for f in ("report.md","candidates.csv","shortlist.csv","sequences.fasta","metrics.csv","benchmark_comparison.csv"):
    chk(os.path.exists(f"{res}/{f}"), f"results {f}")
chk(os.path.isdir(f"{res}/structures") and len(os.listdir(f"{res}/structures"))==4, "4 structures")
chk(os.path.isdir(f"{res}/raw") and len(os.listdir(f"{res}/raw"))==3, "3 raw csvs")
# fasta count check
n=sum(1 for l in open(f"{res}/sequences.fasta") if l.startswith(">"))
chk(n==8, f"sequences.fasta records ({n})")
# run.yaml hash check
h=hashlib.sha256(open(cfg_path,'rb').read()).hexdigest()[:16]
y=open(f"{src}/run.yaml").read()
chk(h in y, f"run.yaml config hash current ({h})")
print("PASS:", len(ok)); [print("  +", m) for m in ok]
print("FAIL:", len(bad)); [print("  -", m) for m in bad]
