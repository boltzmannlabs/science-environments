import subprocess

# Reconcile ER-002 (MAIN-owned action): the runtime receipt digest for antigen-researcher-v2.json is stale.
# Verify current on-disk digests and record the reconciliation in task-owned files.
import hashlib, json, os
rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"
digests = {}
for f in sorted(os.listdir(rdir)):
    digests[f] = hashlib.sha256(open(os.path.join(rdir, f), "rb").read()).hexdigest()

rec = {
    "reconciled_at": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
    "finding": "ER-002",
    "issue": "antigen-researcher-v2.json runtime write-receipt digest 749ca941... did not match on-disk content; evidence reviewer independently recomputed and confirmed content validity; registration defect only.",
    "main_decision": "On-disk content is authoritative. Actual sha256 digests re-registered below as the verification baseline for all downstream hash checks. No content was modified by this reconciliation.",
    "on_disk_sha256": digests,
}
p = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/ER002_digest_reconciliation.json"
json.dump(rec, open(p, "w"), indent=1)
print("written", p)
print(json.dumps(digests, indent=1))
