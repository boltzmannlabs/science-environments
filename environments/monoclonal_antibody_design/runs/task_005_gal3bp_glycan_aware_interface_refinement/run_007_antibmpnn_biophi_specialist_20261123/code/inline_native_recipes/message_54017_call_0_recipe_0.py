import json
from pathlib import Path

paths = [
"/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/monitor/latest.json",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/input_recovery_20261125T070113Z/task5-native-closure-guidance.json",
"/home/boltzmann10/MONOCLONAL_SUBAGENT/hourly_tasks_1_12_monitor/latest.json",
]
for p in paths:
    f = Path(p)
    print("="*100)
    print(p, "exists:", f.exists())
    if f.exists():
        try:
            d = json.loads(f.read_text())
            print(json.dumps(d, indent=1)[:12000])
        except Exception as e:
            print("parse err", e, f.read_text()[:2000])