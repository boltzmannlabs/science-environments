import json, subprocess, datetime
BASE = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_002_igdesign_local"
run = json.load(open(BASE + "/run.json"))
run["completed_utc"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
run["tools_used"][1] = {"tool": "Boltz2", "source": "boltzmann",
  "docs_of_record": ["6afb3e4375ff2e0d02e6ec9d", "6afb3e4ec3dde753301b1ada", "6afb3e597fc9c7f56da82908", "6afb3e64c3dde753301b1ae5"],
  "excluded_deviations": ["6afb36537fc9c7f56da826c9", "6afb369d7426d09ad749d1d1", "6afb36addc1d60e5b460113a", "6afb36d975ff2e0d02e6eb96"],
  "void_never_evaluated": ["6afb361edc1d60e5b4601119", "6afb36c5ef7b50fcff15bdfd"]}
run["outcome"] = {
  "n_generated": 100, "n_gates_pass": 95, "n_unique": 95,
  "panel_of_record": "v3_corrected (designed H1+H2+H3, PDB echo verified exact for all 4)",
  "top4_evaluated": ["cand001", "cand019", "cand067", "cand016"],
  "best": {"candidate": "cand067", "iptm": 0.8618, "ptm": 0.9198, "cdr_plddt": 94.2, "doc": "6afb3e597fc9c7f56da82908"},
  "reference_control": {"iptm": 0.8987, "ptm": 0.9316, "complex_plddt": 0.9424},
  "erratum_resolved": "First panel submitted with reference H2 (designed S54G lost in manual copy); corrected v3 jobs submitted programmatically after user approval; wrong-input jobs retained as excluded deviations."
}
json.dump(run, open(BASE + "/run.json", "w"), indent=1)
# refresh CHECKSUMS (report.md + run.json changed)
import os
lines = []
for root, _, files in os.walk(BASE):
    for fn in sorted(files):
        if fn == "CHECKSUMS.sha256": continue
        p = os.path.join(root, fn)
        h = subprocess.run(["sha256sum", p], capture_output=True, text=True).stdout.split()[0]
        lines.append(f"{h}  {os.path.relpath(p, BASE)}")
open(BASE + "/CHECKSUMS.sha256", "w").write("\n".join(sorted(lines)) + "\n")
v = subprocess.run(["sha256sum", "-c", "CHECKSUMS.sha256"], cwd=BASE, capture_output=True, text=True)
print("run.json updated;", v.stdout.count("OK"), "files checksum-OK")
