import json, subprocess, hashlib

task_dir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
ledger = "/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Build an operational return in the ledger's expected shape from the validated worker records
ret = json.load(open(f"{task_dir}/research/returns/research_return.json"))

op = {
    "schema_version": "2.0",
    "task_id": "task_007_huj3_gp120_fixed_framework_design",
    "run_id": ret["vehicle_session_id"],
    "phase": "research",
    "worker": "antibody-specialist-v2",
    "status": "completed_with_main_actions",
    "scientific_execution_performed": False,
    "findings": [],
    "artifacts": [
        {"path": f"{task_dir}/research/returns/research_return.json",
         "sha256": hashlib.sha256(open(f"{task_dir}/research/returns/research_return.json","rb").read()).hexdigest(),
         "role": "consolidated_research_return"},
    ],
    "blockers": [],
    "next_action": ret["consolidated"]["er002_digest_reconciliation_needed"],
}

# Flatten each leaf record's findings into the operational return with worker attribution
for leaf in ret["leaf_returns"]:
    w = leaf["worker"]
    for f in leaf.get("findings", []):
        g = dict(f)
        g.setdefault("finding_id", f"{w[:2].upper()}-{len(op['findings'])+1:03d}")
        g["source_worker"] = w
        op["findings"].append(g)
    a = leaf.get("artifacts")
    if isinstance(a, list):
        for x in a:
            if isinstance(x, dict) and "path" in x:
                op["artifacts"].append(x)

op["notes"] = ret.get("note", "")
op["native_run_ids"] = ret["validation"]["native_run_ids"]

p = f"{task_dir}/research/returns/operational_research_return.json"
json.dump(op, open(p, "w"), indent=1)
print("findings:", len(op["findings"]), "| artifacts:", len(op["artifacts"]))

r = subprocess.run(f'{ledger} --root "{task_dir}" import-return --file "{p}"', shell=True, capture_output=True, text=True)
print("RC", r.returncode)
print(r.stdout[:1500])
print(r.stderr[-500:])
