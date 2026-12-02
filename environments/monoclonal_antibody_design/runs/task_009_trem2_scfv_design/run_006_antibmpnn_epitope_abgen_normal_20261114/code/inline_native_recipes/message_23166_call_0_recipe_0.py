p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone"
import json, os
for f in ["metrics.json", "report.md", "run.json", "saved_artifacts.json"]:
    fp = os.path.join(p, f)
    print(f, os.path.exists(fp), os.path.getsize(fp) if os.path.exists(fp) else "-")
m = json.load(open(os.path.join(p, "metrics.json")))
print("samples:", list(m["samples"]), "| best iptm:", max(s["boltz2"]["iptm"] for s in m["samples"].values()))
r = json.load(open(os.path.join(p, "run.json")))
print("run status:", r["status"], "| monitor:", r["monitor_state"])
