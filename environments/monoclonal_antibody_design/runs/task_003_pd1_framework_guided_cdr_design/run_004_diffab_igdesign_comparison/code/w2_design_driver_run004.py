"""W2.design driver: local IgDesign (ESM-2 3B LMDesign) antigen-conditioned CDR-H3/L3 redesign.

Memory-safe fp16 recipe per research/sources/S3_local-igdesign-runs.md (6-patch set):
  P1 torch.load map_location cuda; P2 ESM from_pretrained fp16+low_cpu_mem_usage;
  P3 model.half(); P4 recursive fp16 Feature casting; P5 autocast+no_grad sampling;
  P6 fp16-safe sentinel in prevent_invalid_tokens.
Masks per frozen contract (inputs/w2_region_map_decision.json):
  hcdr3 heavy 0-based [98,107) = placeholder GGGSGGGSS (framework H97/K98 protected)
  lcdr3 light 0-based [88,98) = placeholder GGGSGGGSGS (verified == tool annotation)
Sampling: 32 unique-seed scopes; T_pmpnn 0.5, T_lm 0.5 (main.py platform defaults).
Raw stdout/stderr -> logs/design_run.log (nohup, unbuffered).
"""
import json
import sys
import time
import os

IGD_SRC = "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src"
sys.path.insert(0, IGD_SRC)
RUN = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/W2"

import torch  # noqa: E402

# ---- P1: cuda map_location for the 11.5GB LMDesign ckpt ----
_orig_load = torch.load
def _patched_load(*a, **k):
    k.setdefault("map_location", "cuda:0")
    k.setdefault("weights_only", False)  # torch>=2.6 default flip; trusted local ckpt (hashed in tool_evidence)
    return _orig_load(*a, **k)
torch.load = _patched_load

# ---- P2: fp16 + low_cpu_mem_usage ESM load ----
import igdesign.models.lmdesign_model as ldm  # noqa: E402
_orig_flm = ldm.load_language_model
def _patched_flm(cfg):
    from transformers import EsmForMaskedLM
    return EsmForMaskedLM.from_pretrained(
        cfg["pretrained_language_model_name_or_path"],
        torch_dtype=torch.float16, low_cpu_mem_usage=True)
ldm.load_language_model = _patched_flm

# ---- P6: fp16-safe sentinel ----
import igdesign.inference_utils as iu  # noqa: E402
_orig_pit = iu.prevent_invalid_tokens
def _patched_pit(logits):
    import re
    from igdesign.tokenization import AA_TO_IDX
    valid = [i for t, i in AA_TO_IDX.items() if re.match("[A-Z]|<pad>", t)]
    inv = [i for i in range(logits.shape[-1]) if i not in valid]
    logits[:, :, inv] = torch.finfo(logits.dtype).min / 10
    return logits
iu.prevent_invalid_tokens = _patched_pit
import igdesign.models.lmdesign_model as ldm2  # some refs bind locally
for mod in (ldm2,):
    if hasattr(mod, "prevent_invalid_tokens"):
        mod.prevent_invalid_tokens = _patched_pit

from pytorch_lightning import seed_everything  # noqa: E402
from igdesign.model_wrapper import LMDesignIFWrapper  # noqa: E402
from igdesign.inference_utils import sample  # noqa: E402
from igdesign.utils import safe_to_device  # noqa: E402
from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset  # noqa: E402

CFG = {
    "structure_path": f"{RUN}/inputs/stage0_complex.pdb",
    "lmdesign_checkpoint": "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igdesign_acvr2b_holdout.ckpt",
    "pmpnn_checkpoint": "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/ckpts/igmpnn_acvr2b_holdout.ckpt",
    "save_path": f"{RUN}/outputs/w2_samples_raw.csv",
    "region_order": ["hcdr3", "lcdr3"],
    "regions": {
        "hcdr3": {"positions": list(range(98, 107)), "chain": "heavy", "temperature": 0.5},
        "lcdr3": {"positions": list(range(88, 98)), "chain": "light", "temperature": 0.5},
    },
    "lmdesign_num_decoding_orders": 1,
    "lmdesign_num_pmpnn_seqs": 1,
    "lmdesign_num_lm_seqs": 1,
    "lmdesign_pmpnn_logit_temperature": 0.5,
    "lmdesign_output_logit_temperature": 0.5,
    "independent_loss": True,
    "condition_on_light_chain": False,   # forced false by lcdr3 in region_order (predict mode)
    "condition_on_antigen": True,
    "predict_light_chain": True,
    "batch_size": 1,
    "num_batches": 1,
    "random_seed": 0,
    "epitope_idxs_or_all": "all",
    "antigen_chain_id": "A", "heavy_chain_id": "H", "light_chain_id": "L",
}

# ---- P4: recursive fp16 casting incl Feature objects ----
def to_half(obj, _seen=None):
    _seen = _seen if _seen is not None else set()
    if id(obj) in _seen:
        return obj
    if torch.is_tensor(obj):
        return obj.half() if obj.is_floating_point() else obj
    if isinstance(obj, dict):
        _seen.add(id(obj))
        return {k: to_half(v, _seen) for k, v in obj.items()}
    if isinstance(obj, tuple):
        _seen.add(id(obj))
        vals = [to_half(v, _seen) for v in obj]
        try:  # preserve NamedTuple subclasses (e.g. FeatureDescription)
            return type(obj)(*vals)
        except TypeError:
            return tuple(vals)
    if isinstance(obj, list):
        _seen.add(id(obj))
        return [to_half(v, _seen) for v in obj]
    if (not isinstance(obj, type)) and hasattr(obj, "__dict__") \
            and isinstance(getattr(obj, "__dict__"), dict):
        _seen.add(id(obj))
        for k, v in list(vars(obj).items()):
            try:
                setattr(obj, k, to_half(v, _seen))
            except (TypeError, AttributeError):
                pass  # immutable/slot-guarded member: leave as-is
        return obj
    return obj

def main():
    t0 = time.time()
    os.makedirs(f"{RUN}/outputs", exist_ok=True)
    model = LMDesignIFWrapper.load_from_checkpoint(
        CFG["lmdesign_checkpoint"], strict=False, pmpnn_path=CFG["pmpnn_checkpoint"])
    model = model.eval()
    model.cuda()
    model.half()  # ---- P3 ----
    print(f"[load] model loaded+halved in {time.time()-t0:.1f}s", flush=True)

    cfg = dict(CFG)
    dataset_cfg = {
        "pdb": "stage0_complex", "pdb_path": cfg["structure_path"],
        "heavy": {"chain": cfg["heavy_chain_id"], "has_sequence": True, "has_coords": True, "sequence": None},
        "light": {"chain": cfg["light_chain_id"], "has_sequence": True, "has_coords": True, "coords": None},
        "antigens": [{"chain": cfg["antigen_chain_id"], "has_sequence": True, "has_coords": True, "sequence": None}],
        "epitopes": {},
        "num_samples": 1, "name": "stage0_complex",
    }
    dataset = PdbAntibodyDataset([dataset_cfg], include_light_chains=True, ag_crop_method="none")
    batch = [dataset[0]]
    batch = safe_to_device(batch, model.device)
    collated = model.collate(batch, precollate=dataset.collate)
    collated["tokenized_sequences"] = collated["tokenized_sequences"].long()
    collated = to_half(collated)  # ---- P4 (on collated batch incl features) ----
    print(f"[data] batch built: {collated['tokenized_sequences'].shape}, chains="
          f"{collated['chain_ids'].unique().tolist()}", flush=True)

    light_offset = (collated["chain_ids"][0] == 0).sum().item()
    for region in cfg["regions"].values():
        pos = torch.LongTensor(region["positions"])
        region["offset_positions"] = pos if region["chain"] == "heavy" else pos + light_offset
    print(f"[data] light_chain_offset={light_offset}; "
          f"hcdr3 off={cfg['regions']['hcdr3']['offset_positions'].tolist()}; "
          f"lcdr3 off={cfg['regions']['lcdr3']['offset_positions'].tolist()}", flush=True)

    # ---- 32 samples: sequential scopes, unique seed each (P5 autocast inside sample loop) ----
    frames = []
    for i in range(32):
        seed_everything(2000 + i)
        with torch.autocast("cuda", torch.float16):
            with torch.no_grad():
                df = sample(model=model, batch=collated, cfg=cfg, save_root=None)
        row = df.iloc[0]
        frames.append({"scope_seed": 2000 + i, "sampled_seq": row["sampled_seq"],
                       **{c: row.get(c) for c in df.columns if c.startswith("ce_loss")}})
        print(f"[sample] {i+1}/32 seed={2000+i} seq={row['sampled_seq']}", flush=True)
    import pandas as pd
    out = pd.DataFrame(frames)
    out.to_csv(cfg["save_path"], index=False)
    print(f"DONE samples=32 -> {cfg['save_path']} in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
