import json, zipfile
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
for cand in ("s1_cand13","s2_cand13","s3_cand36"):
    for f in sorted(RES.glob(f"{cand}_zip_path_*.zip")):
        z = zipfile.ZipFile(f)
        names = [n for n in z.namelist() if n.endswith(".json") or "confidence" in n.lower() or n.endswith("model_0.npz")]
        conf = [n for n in z.namelist() if "confidence" in n.lower() or n.endswith("model_0.npz") or ("predictions" in n and n.endswith(".json"))]
        print(cand, "->", conf[:6])
