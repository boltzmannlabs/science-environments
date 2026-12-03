import json, zipfile, numpy as np
from pathlib import Path
RES = Path("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_epitope_abgen_local/raw")
summary = {}
for cand in ("s1_cand13","s2_cand13","s3_cand36"):
    zf = next(sorted(RES.glob(f"{cand}_zip_path_*.zip")))
    z = zipfile.ZipFile(zf)
    conf = json.loads(z.read("boltz_outputs/boltz_results_1/predictions/1/confidence_1_model_0.json"))
    plddt = np.load(__import__("io").BytesIO(z.read("boltz_outputs/boltz_results_1/predictions/1/plddt_1_model_0.npz")))
    # persist confidence json
    (RES/f"{cand}_confidence.json").write_text(json.dumps(conf, indent=1))
    ptm = conf.get("ptm"); iptm = conf.get("iptm"); 
    # complex plddt from npz (chain A 1-126, chain B 127-371)
    pl = plddt["plddt"] if "plddt" in plddt.files else plddt[list(plddt.files)[0]]
    summary[cand] = dict(ptm=ptm, iptm=iptm, keys=list(conf.keys())[:12],
                          complex_plddt_mean=round(float(np.mean(pl)),4),
                          complex_plddt_shape=list(pl.shape) if hasattr(pl,'shape') else None)
    print(cand, json.dumps(summary[cand]))
(RES/"boltz2_native_confidence_summary.json").write_text(json.dumps(summary, indent=1))
