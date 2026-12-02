import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
dtypes = {}
for k,v in sd.items():
    dtypes.setdefault(str(v.dtype), []).append(k)
for dt, keys in dtypes.items():
    n = sum(sd[k].numel() for k in keys)
    print(f'{dt}: {len(keys)} tensors, {n} elems, {n*sd[keys[0]].element_size()/1e9:.2f} GB')
print()
print('sample model keys:')
mk = [k for k in sd if k.startswith('model')]
for k in mk[:25]:
    print(' ', k, tuple(sd[k].shape), sd[k].dtype)
print('  ...')
for k in mk[-10:]:
    print(' ', k, tuple(sd[k].shape), sd[k].dtype)
# biggest tensors
big = sorted(sd.items(), key=lambda kv: -kv[1].numel())[:10]
print('biggest:')
for k,v in big: print(' ', k, tuple(v.shape), v.dtype)
print()
print('hyper_parameters keys:', list(ckpt['hyper_parameters'].keys()))
