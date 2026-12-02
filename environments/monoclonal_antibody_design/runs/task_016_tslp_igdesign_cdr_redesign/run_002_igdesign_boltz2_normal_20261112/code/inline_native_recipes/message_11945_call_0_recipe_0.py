import safetensors
# It's a safetensors container? Check header
with open('ckpts/igdesign_acvr2b_holdout.ckpt','rb') as f:
    import struct
    n = struct.unpack('<Q', f.read(8))[0]
    header = f.read(n)
import json
h = json.loads(header)
keys = [k for k in h.keys() if k != '__metadata__']
print('num tensors:', len(keys))
# group by prefix
from collections import Counter, defaultdict
prefixes = defaultdict(lambda: [0,0])
for k in keys:
    p = k.split('.')[0]
    prefixes[p][0] += 1
    prefixes[p][1] += h[k]['data_offset'][1]-h[k]['data_offset'][0]
for p,(cnt,bytes_) in sorted(prefixes.items()):
    print(f'{p}: {cnt} tensors, {bytes_/1e9:.2f} GB')
print('metadata:', h.get('__metadata__'))
