import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
cfg = ckpt['hyper_parameters']['cfg']
print(type(cfg))
try:
    from omegaconf import OmegaConf
    d = OmegaConf.to_container(cfg, resolve=True)
    import json
    def brief(o, depth=0):
        if isinstance(o, dict):
            return {k: brief(v, depth+1) for k,v in o.items()}
        if isinstance(o, list) and len(o) > 6:
            return [brief(o[0], depth+1), f'...({len(o)} items)']
        if isinstance(o, list):
            return [brief(v, depth+1) for v in o]
        return o
    print(json.dumps(brief(d), indent=1, default=str)[:4000])
except Exception as e:
    print('omegaconf fail:', e)
    print(list(cfg.keys()) if hasattr(cfg,'keys') else 'no keys')
