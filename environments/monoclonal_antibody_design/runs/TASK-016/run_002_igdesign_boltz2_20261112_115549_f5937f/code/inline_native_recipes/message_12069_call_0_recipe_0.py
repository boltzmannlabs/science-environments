import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
storages = {}
for k,v in sd.items():
    s = v.untyped_storage()
    storages.setdefault(id(s), v)
print('unique storages:', len(storages))
print('unique storage bytes:', sum(v.untyped_storage().nbytes() for v in storages.values())/1e9)
# find tensors sharing storage
from collections import defaultdict
by_storage = defaultdict(list)
for k,v in sd.items():
    by_storage[id(v.untyped_storage())].append(k)
shared = {k:v for k,v in by_storage.items() if len(v)>1}
print('shared storage groups:', len(shared))
for k, keys in list(shared.items())[:5]:
    print(' group with', len(keys), 'keys, e.g.', keys[:3])
