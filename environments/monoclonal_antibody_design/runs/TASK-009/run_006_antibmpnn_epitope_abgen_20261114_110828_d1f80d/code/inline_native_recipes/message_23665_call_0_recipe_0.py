import zipfile, json
from pathlib import Path
R1 = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched")
z = zipfile.ZipFile(R1 / "raw/cand10_v2_outputs.zip")
conf = [n for n in z.namelist() if "confidence" in n and n.endswith(".json")]
print("conf files:", conf)
d = json.loads(z.read(conf[0]))
print("keys:", list(d.keys()))
print({k: d[k] for k in d if not isinstance(d[k], (list, dict))})
