#!/usr/bin/env python
"""Task_012 IgDesign generation driver (memory-safe RTX-3090 recipe).

Adapted from the proven sibling wrappers (task_013/014/015 run_igdesign*.py):
torch.load -> cuda map, ESM fp16 low_cpu_mem, model half for language path,
prevent_invalid_tokens fp16-safe, fp16 batch casts, autocast sampling.
Config YAML drives scope (region_order) and sampling (1-shot or 100).
"""
import os, sys, yaml, pickle, argparse
from datetime import datetime

import torch
_orig_torch_load = torch.load
def _torch_load_compat(f, *a, **k):
    k.setdefault('weights_only', False)
    k.setdefault('map_location', 'cuda')
    return _orig_torch_load(f, *a, **k)
torch.load = _torch_load_compat

import pandas as pd

REPO = '/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign'
sys.path.insert(0, os.path.join(REPO, 'src'))

from pytorch_lightning import seed_everything
from igdesign.model_wrapper import LMDesignIFWrapper
from igdesign.inference_utils import sample
from igdesign.utils import safe_to_device
from igdesign.data.datasets.pdb_antibody import PdbAntibodyDataset
import igdesign.inference_utils as _iu

_orig_pit = _iu.prevent_invalid_tokens
def _pit_dtype_aware(logits):
    return _orig_pit(logits.float()).to(logits.dtype)
_iu.prevent_invalid_tokens = _pit_dtype_aware


def load_model(cfg):
    import igdesign.models.lmdesign_model as lmd
    real_ecls = lmd.EsmForMaskedLM
    class _GpuFp16Esm(real_ecls):
        @classmethod
        def from_pretrained(cls, *a, **k):
            k['torch_dtype'] = torch.float16
            k['device_map'] = 'cuda:0'
            k['low_cpu_mem_usage'] = True
            return super().from_pretrained(*a, **k)
    lmd.EsmForMaskedLM = _GpuFp16Esm
    try:
        ckpt = torch.load(cfg['lmdesign_checkpoint'], map_location='cuda', weights_only=False)
        hp = ckpt['hyper_parameters']
        model = LMDesignIFWrapper(hp['cfg'], res_dim_hidden=hp['res_dim_hidden'],
                                  pair_dim_hidden=hp['pair_dim_hidden'],
                                  pmpnn_path=cfg['pmpnn_checkpoint'])
        model = model.cuda()
        model.load_state_dict(ckpt['state_dict'], strict=False)
        del ckpt
        torch.cuda.empty_cache()
    finally:
        lmd.EsmForMaskedLM = real_ecls
    model = model.eval()
    model.model.structure_model.float().cuda()
    model.model.language_model.half().cuda()
    for mname, mod in model.model.named_children():
        if mname not in ('language_model', 'structure_model'):
            mod.half().cuda()
    for mname, mod in model.named_children():
        if mname != 'model':
            mod.half().cuda()
    _orig_refine = model.model.refine_step
    def _refine_fp16(sequence, structure_node_feats, structure_logits, **kw):
        return _orig_refine(sequence, structure_node_feats.half(),
                            structure_logits.half(), **kw)
    model.model.refine_step = _refine_fp16
    return model


def load_batch(model, cfg):
    pdb_path = cfg['structure_path']
    pdb_name = pdb_path.split('/')[-1].split('.')[0]
    epitope = {} if cfg['epitope_idxs_or_all'] == 'all' else {
        cfg['antigen_chain_id']: {'indices': cfg['epitope_idxs_or_all']}}
    dataset_cfg = {
        'pdb': pdb_name, 'pdb_path': pdb_path,
        'heavy': {'chain': cfg['heavy_chain_id'], 'has_sequence': True,
                  'has_coords': True, 'sequence': None},
        'light': {'chain': cfg['light_chain_id'], 'has_sequence': True,
                  'has_coords': True, 'coords': None},
        'antigens': [{'chain': cfg['antigen_chain_id'], 'has_sequence': True,
                      'has_coords': True, 'sequence': None}],
        'epitopes': epitope, 'num_samples': 1, 'name': pdb_name,
    }
    if cfg['epitope_idxs_or_all'] == 'all':
        dataset = PdbAntibodyDataset([dataset_cfg], include_light_chains=True, ag_crop_method='none')
    else:
        dataset = PdbAntibodyDataset([dataset_cfg], include_light_chains=True)
    batch = [dataset[idx] for idx in range(1)]
    batch = safe_to_device(batch, model.device)
    collated = model.collate(batch, precollate=dataset.collate)
    collated['tokenized_sequences'] = collated['tokenized_sequences'].long()
    return collated


def _cast_fp16(obj):
    if torch.is_tensor(obj):
        return obj.half() if obj.dtype in (torch.float32, torch.float64) else obj
    if isinstance(obj, dict):
        return {k: _cast_fp16(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        t = type(obj)
        return t(_cast_fp16(x) for x in obj)
    return obj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    args = ap.parse_args()
    with open(args.config) as f:
        cfg = yaml.safe_load(f)
    for field in cfg['region_order']:
        assert field in cfg['regions'], f'{field} missing'
    assert os.path.exists(cfg['structure_path'])
    assert os.path.exists(cfg['lmdesign_checkpoint'])
    assert os.path.exists(cfg['pmpnn_checkpoint'])
    t0 = datetime.now()
    model = load_model(cfg)
    print(f'Model loaded {datetime.now()-t0}', flush=True)
    seed_everything(cfg['random_seed'])
    batch = load_batch(model, cfg)
    batch = _cast_fp16(batch)
    light_offset = (batch['chain_ids'][0] == 0).sum().item()
    for region in cfg['regions']:
        pos = cfg['regions'][region]['positions']
        cfg['regions'][region]['positions'] = torch.LongTensor(pos)
        if cfg['regions'][region]['chain'] == 'heavy':
            cfg['regions'][region]['offset_positions'] = cfg['regions'][region]['positions']
        else:
            cfg['regions'][region]['offset_positions'] = cfg['regions'][region]['positions'] + light_offset
    save_path = cfg['save_path']
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    with torch.autocast('cuda', dtype=torch.float16):
        df = sample(model=model, batch=batch, cfg=cfg, save_root=None)
    df[cfg['region_order']] = df.sampled_seq.apply(lambda x: pd.Series(x.split('|')))
    df = df.drop(columns=['sampled_seq'])
    df = df[cfg['region_order'] + [c for c in df.columns if c not in cfg['region_order']]]
    df.to_csv(save_path, index=False)
    with open(save_path.replace('.csv', '_config.pkl'), 'wb') as f:
        pickle.dump(cfg, f)
    print(f'Saved {len(df)} samples to {save_path}')


if __name__ == '__main__':
    main()
