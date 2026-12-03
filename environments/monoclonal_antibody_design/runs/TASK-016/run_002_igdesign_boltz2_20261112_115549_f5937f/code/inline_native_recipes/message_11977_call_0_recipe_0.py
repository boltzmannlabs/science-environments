import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', mmap=True, map_location='cpu')
print('top-level keys:', list(ckpt.keys())[:10])
hp = ckpt.get('hyper_parameters', {})
print('hyper_parameters keys:', list(hp.keys()))
cfg = hp.get('cfg')
print('cfg type:', type(cfg))
if cfg is not None:
    d = dict(cfg) if hasattr(cfg,'keys') else None
    if d:
        for k in d:
            v = d[k]
            if isinstance(v, str) and len(v) < 200:
                print(f'  cfg[{k!r}] = {v!r}')
            elif hasattr(v,'keys'):
                print(f'  cfg[{k!r}] = <dict keys={list(v.keys())[:20]}>')
        # look for the LM path
        def find_key(obj, target, path=''):
            if isinstance(obj, dict):
                for k,v in obj.items():
                    if target in str(k):
                        print('FOUND', path+'/'+str(k), '=', v)
                    find_key(v, target, path+'/'+str(k))
        find_key(cfg, 'pretrained_language_model_name_or_path')
