import json, subprocess, hashlib

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ret = json.load(open(f"{task_dir}/research/returns/research_return.json"))
run_ids = ret["validation"]["native_run_ids"]

# Import each LEAF worker record separately (approved worker names) with its native run id
import os
os.makedirs(f"{task_dir}/research/returns/ledger_imports", exist_ok=True)

for leaf in ret["leaf_returns"]:
    w = leaf["worker"]
    rid = run_ids[w]
    op = {
        "schema_version": "2.0",
        "task_id": "task_007_huj3_gp120_fixed_framework_design",
        "run_id": ret["vehicle_session_id"],
        "native_run_id": rid,
        "phase": "research",
        "worker": w,
        "status": "completed",
        "scientific_execution_performed": False,
        "findings": leaf.get("findings", []),
        "artifacts": leaf.get("artifacts", []) if isinstance(leaf.get("artifacts"), list) else [],
        "blockers": [],
        "note": "imported from vehicle-assembled research_return.json leaf_returns (coordinator JSON consolidation interrupted by provider 429; content verbatim from disk)",
    }
    p = f"{task_dir}/research/returns/ledger_imports/{w}.json"
    json.dump(op, open(p, "w"), indent=1)
    r = subprocess.run(f'{ledger} --root "{task_dir}" import-return --file "{p}"', shell=True, capture_output=True, text=True)
    print(w, "RC", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])
