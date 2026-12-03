import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
hp = ckpt['hyper_parameters']
cfg = hp['cfg']
def dump(obj, indent=0, maxdepth=3):
    pad = '  '*indent
    if isinstance(obj, dict):
        for k,v in obj.items():
            if isinstance(v,(dict,list)) and indent < maxdepth:
                print(f'{pad}{k}:')
                dump(v, indent+1, maxdepth)
            else:
                s = str(v)
                if len(s) > 120: s = s[:120]+'...'
                print(f'{pad}{k} = {s}')
    elif isinstance(obj, list):
        for i,v in enumerate(obj[:10]):
            print(f'{pad}[{i}] = {str(v)[:80]}')
print('res_dim_hidden:', hp.get('res_dim_hidden'), 'pair_dim_hidden:', hp.get('pair_dim_hidden'))
print('=== cfg ===')
dump(cfg)
