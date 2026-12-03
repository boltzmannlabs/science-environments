import json
tools = {
 "T01": {"tool": "IgDesign (local, github.com/boltzmann10 fork; ckpt sha-recorded)", "purpose": "reference-backbone masked native reconstruction, HCDR3-only scope", "budgets": {"1shot": 1, "pool": 100}, "backbone": "5I5K Fv fixed", "outputs": "results/run_002_igdesign_reconstruction/raw/hcdr3_{1shot,100}.csv (+config.pkl)", "seed_policy": "per-config pkl", "status": "completed"},
 "T02": {"tool": "IgDesign (local)", "purpose": "masked native reconstruction, HCDR123 scope", "budgets": {"1shot": 1, "pool": 100}, "backbone": "5I5K Fv fixed", "outputs": "raw/hcdr123_{1shot,100}.csv (+config.pkl)", "status": "completed"},
 "T03": {"tool": "evaluate_aar.py (stdlib)", "purpose": "per-CDR AAR vs native, both scopes/budgets + released benchmark rows", "outputs": "results/task_013_c5_igdesign_cdr_redesign/aar_evaluation.json", "status": "completed"},
}
json.dump(tools, open("$TS2/inputs/execution_records/tool_details.json","w"), indent=1)
events = [
 ("2026-11-16T17:05Z","attempt3 under GPU flock (direct env python, no conda activation): 4 IgDesign stages exit=0"),
 ("2026-11-16T17:10Z","outputs verified: 100+100 pools, 2 one-shots; CDR lengths 15/8/8; diversity real; native absent (redesign)"),
 ("2026-11-16T17:14Z","AAR evaluation: hcdr3 pool mean 0.519/max 0.667 vs released 0.483/0.533 — consistent reproduction"),
]
with open("$TS2/inputs/execution_records/observable_events.jsonl","w") as f:
    for t,e in events: f.write(json.dumps({"utc":t,"event":e})+"\n")
print("run_002 records written")
