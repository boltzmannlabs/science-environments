import json, zipfile
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
z = None
for f in sorted(RES.glob("s1_cand13_zip_path_*.zip")):
    zz = zipfile.ZipFile(f)
    print(f.name, "members:", zz.namelist()[:15])
    z = zz
