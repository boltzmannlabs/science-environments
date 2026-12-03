import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
tot_elems = sum(v.numel() for v in sd.values())
tot_bytes = sum(v.numel()*v.element_size() for v in sd.values())
print('total elems:', tot_elems)
print('total bytes:', tot_bytes, '=', tot_bytes/1e9, 'GB')
# check a specific big tensor
v = sd['model.structural_adapter.attention.in_proj_weight']
print('sample:', v.dtype, v.element_size(), v.numel(), v.numel()*v.element_size())
# distribution of element sizes
from collections import Counter
c = Counter((str(v.dtype), v.element_size()) for v in sd.values())
print(c)
