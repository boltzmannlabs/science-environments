import json
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
r = json.loads((RES/"s1_cand13_native_result.json").read_text())
od = r["OutputData"]
for k, v in od.items():
    if isinstance(v, dict):
        print(k, "->", json.dumps(v)[:400])
