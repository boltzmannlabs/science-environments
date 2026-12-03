import json
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
rj = json.loads((B/"results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/run.json").read_text())
print("evidence keys:", sorted(rj["evidence"].keys()))
print("full_config:", rj["evidence"].get("full_config"))
print("full_config_sha256:", (rj["evidence"].get("full_config_sha256") or "")[:20])
print("excluded_lane:", rj["artifact_links"].get("excluded_lane"))
