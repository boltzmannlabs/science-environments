import torch
print('loading to cuda...', flush=True)
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
print('num keys:', len(sd))
# param total
n = sum(v.numel() for k,v in sd.items() if v.is_floating_point())
print('floating point elements:', n, '-> fp32 GB:', n*4/1e9)
# key prefixes
from collections import Counter
c = Counter(k.split('.')[0] for k in sd)
print(c)
# optimizer?
has_opt = any('optimizer' in k.lower() for k in sd)
print('has optimizer keys:', has_opt)
