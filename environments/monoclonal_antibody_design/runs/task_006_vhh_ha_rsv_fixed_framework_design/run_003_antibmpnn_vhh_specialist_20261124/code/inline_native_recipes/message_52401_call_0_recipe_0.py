import csv, json
from pathlib import Path
base = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2/wfB/antibmpnn_platform/extracted")
csvs = list(base.rglob("*.csv"))
print("csvs:", csvs)
for c in csvs[:2]:
    rows = list(csv.reader(open(c)))
    print(c.name, "rows:", len(rows))
    if "results" in c.name and rows:
        print("header:", rows[0][:6])
        for r in rows[1:3]:
            print("row sample:", [x[:40] for x in r[:4]])
mf = list(base.rglob("run_manifest.json"))
if mf:
    d = json.load(open(mf[0]))
    print("manifest seq count:", d.get("sequence_count"), "/", d.get("expected_sequence_count"))
