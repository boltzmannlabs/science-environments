import json, zipfile, io
import numpy as np
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
summary = {}
for cand in ("s1_cand13","s2_cand13","s3_cand36"):
    ziplist = sorted(RES.glob(f"{cand}_zip_path_*.zip"))
    zf = ziplist[0]
    z = zipfile.ZipFile(zf)
    conf = json.loads(z.read("boltz_outputs/boltz_results_1/predictions/1/confidence_1_model_0.json"))
    plddt_npz = np.load(io.BytesIO(z.read("boltz_outputs/boltz_results_1/predictions/1/plddt_1_model_0.npz")))
    (RES/f"{cand}_confidence.json").write_text(json.dumps(conf, indent=1))
    key = "plddt" if "plddt" in plddt_npz.files else plddt_npz.files[0]
    pl = plddt_npz[key]
    summary[cand] = dict(ptm=conf.get("ptm"), iptm=conf.get("iptm"),
                          conf_keys=sorted(conf.keys()),
                          plddt_npz_keys=plddt_npz.files, plddt_len=int(pl.shape[0]),
                          complex_plddt_mean=round(float(np.mean(pl)),4),
                          antigen_plddt_mean=round(float(np.mean(pl[:126])),4),
                          scfv_plddt_mean=round(float(np.mean(pl[126:])),4))
    print(cand, json.dumps(summary[cand]))
(RES/"boltz2_native_confidence_summary.json").write_text(json.dumps(summary, indent=1))
print("saved summary")
