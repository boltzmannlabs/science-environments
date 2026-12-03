import torch
ckpt = torch.load('ckpts/igdesign_acvr2b_holdout.ckpt', map_location='cuda:0')
sd = ckpt['state_dict']
# dedupe by data_ptr
from collections import defaultdict
seen = {}
for k,v in sd.items():
    if not v.is_floating_point(): continue
    ptr = v.data_ptr()
    # storage size for this tensor
    seen.setdefault(ptr, (k, v.numel(), v.untyped_storage().nbytes()))
# sum unique storage nbytes
tot = sum(x[2] for x in seen.values())
print('unique data_ptrs:', len(seen))
print('sum unique storage nbytes GB:', tot/1e9)
# How many tensors point to same ptr?
by_ptr = defaultdict(list)
for k,v in sd.items():
    if v.is_floating_point(): by_ptr[v.data_ptr()].append(k)
multi = {p:ks for p,ks in by_ptr.items() if len(ks)>1}
print('ptrs with >1 tensor:', len(multi))
for p,ks in list(multi.items())[:3]:
    print('  example ptr group size', len(ks), ks[:4])
