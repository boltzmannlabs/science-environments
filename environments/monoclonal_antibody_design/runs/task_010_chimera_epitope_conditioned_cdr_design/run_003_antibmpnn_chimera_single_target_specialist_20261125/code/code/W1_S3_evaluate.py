#!/usr/bin/env python3
"""W1_S3: official evaluation of converted predictions on Tier A (75 complexes).

Uses the pinned-source baselines harness (evaluate_prediction_full) exactly as P4 validated.
Aggregates mean±std (ddof=0) and writes per-complex CSV + metrics JSON.
"""
import json, os, sys, csv
import numpy as np
import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass
import torch

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
REPO = os.path.join(ROOT, "inputs_external/chimera-bench-repo")
sys.path.insert(0, os.path.join(ROOT, "work/benchmark_shim"))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "baselines"))
from chimera_utils import evaluate_prediction_full, load_native_complex

FEAT_DIR = os.path.join(ROOT, "inputs_external/chimera_data/complex_features")
PRED_DIR = os.path.join(ROOT, "runs_w1_v2/predictions")

rows = []
skipped = []
for f in sorted(os.listdir(PRED_DIR)):
    if not f.endswith(".pt"):
        continue
    data = torch.load(os.path.join(PRED_DIR, f), map_location="cpu")
    cid = data["complex_id"]
    native = load_native_complex(cid, FEAT_DIR)
    feat = native["feat"]
    try:
        r = evaluate_prediction_full(data, native, "H3", feat, numbering_scheme=None)
        r.pop("feat", None)
        rows.append(r)
    except Exception as e:
        skipped.append({"complex_id": cid, "error": f"{type(e).__name__}: {e}"})

KEYS = ["aar", "caar", "rmsd", "fnat", "dockq", "epitope_f1", "irmsd", "tm_score", "chimera_s", "chimera_b"]
agg = {}
for k in KEYS:
    vals = [r[k] for r in rows if isinstance(r.get(k), (int, float)) and r.get(k) != float("inf")]
    if vals:
        agg[k] = {"mean": float(np.mean(vals)), "std": float(np.std(vals)), "n": len(vals)}

with open(os.path.join(ROOT, "runs_w1_v2/evaluation_per_complex.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["complex_id", "cdr_type"] + KEYS, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)

json.dump({"metrics": agg, "n_evaluated": len(rows), "skipped": skipped},
          open(os.path.join(ROOT, "runs_w1_v2/evaluation_metrics.json"), "w"), indent=2)
print(json.dumps({"n": len(rows), "skipped": len(skipped),
                  "aar": round(agg.get("aar", {}).get("mean", -1), 4),
                  "caar": round(agg.get("caar", {}).get("mean", -1), 4),
                  "rmsd": round(agg.get("rmsd", {}).get("mean", -1), 3),
                  "fnat": round(agg.get("fnat", {}).get("mean", -1), 4),
                  "dockq": round(agg.get("dockq", {}).get("mean", -1), 4),
                  "epitope_f1": round(agg.get("epitope_f1", {}).get("mean", -1), 4)}))
