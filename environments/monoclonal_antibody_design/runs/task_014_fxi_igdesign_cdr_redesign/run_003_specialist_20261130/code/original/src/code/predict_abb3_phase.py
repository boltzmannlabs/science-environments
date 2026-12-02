#!/usr/bin/env python
"""PH_PREDICT: ABB3 onehot plddt-loss predictions for new-phase panel (native first)."""
import json, sys, time, hashlib
from pathlib import Path

N = Path(__file__).resolve().parents[2]
CKPT = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/inputs/abb3_weights/plddt-loss/best_second_stage.ckpt")
REPO = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/inputs/abb3_repo/src")
SHA = "421aa6c52a5152f781b35007411985146fb520a90286a955161cb8e50584d615"
assert hashlib.sha256(CKPT.read_bytes()).hexdigest() == SHA
sys.path.insert(0, str(REPO))
import torch, ml_collections.config_dict.config_dict
torch.serialization.add_safe_globals([ml_collections.config_dict.config_dict.ConfigDict])
from abodybuilder3.utils import string_to_input, output_to_pdb, add_atom37_to_output
from abodybuilder3.lightning_module import LitABB3
model = LitABB3.load_from_checkpoint(str(CKPT)).model.cuda().eval()
panel = json.loads((N / "results/panel_phase.json").read_text())["panel"]
out = N / "results/raw/abb3_structures"
out.mkdir(parents=True, exist_ok=True)
meta = {"predictor": "ABB3 onehot plddt-loss", "checkpoint_sha256": SHA, "times": {}}
for item in panel:  # native first (panel[0])
    cid, vh, vl = item["candidate_id"], item["vh"], item["vl"]
    assert len(vh) == 120 and len(vl) == 107
    t = time.time()
    ab = string_to_input(heavy=vh, light=vl)
    batch = {}
    for k, v in ab.items():
        batch[k] = v.unsqueeze(0).cuda() if isinstance(v, torch.Tensor) and k not in ("single", "pair") else (v.cuda() if isinstance(v, torch.Tensor) else v)
    with torch.no_grad():
        o = model(batch, batch["aatype"])
        o = add_atom37_to_output(o, ab["aatype"].cuda())
    (out / f"{cid}.pdb").write_text(output_to_pdb(o, ab))
    meta["times"][cid] = round(time.time() - t, 3)
    print("PRED", cid, meta["times"][cid], flush=True)
(N / "results/raw/abb3_predict_meta.json").write_text(json.dumps(meta, indent=2))
print("DONE", len(panel), flush=True)
