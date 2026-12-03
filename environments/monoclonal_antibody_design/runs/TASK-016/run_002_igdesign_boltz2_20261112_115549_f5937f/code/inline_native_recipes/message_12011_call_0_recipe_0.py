import zipfile, struct, torch
z = zipfile.ZipFile('ckpts/igdesign_acvr2b_holdout.ckpt')
# find data.pkl and read it to see storage references
# Instead: check a specific storage entry size vs tensor size
names = z.namelist()
# The pkl is small; parse it
import pickle, io
data = z.open('test_igdesign/data.pkl').read()
# We need torch's unpickler; simpler: use torch.load with map_location cpu but inspect one tensor's storage
# Alternative: torch.load the whole thing to CPU would OOM. Instead read raw:
# In zip checkpoint format, storages are data/0, data/1, ... Let's check the pkl content for sizes
# Use pickletools to find storage sizes without full load
import pickletools
ops = []
try:
    for op in pickletools.genops(io.BytesIO(data)):
        ops.append(op)
except Exception as e:
    pass
# Find BUILD/REDUCE calls referencing storage
# Simpler heuristic: search for 'size' patterns
# Let's just check: total of data entries / num float tensors
float_entries = [n for n in names if n.startswith('test_igdesign/data/') and n != 'test_igdesign/data.pkl']
sizes = [z.getinfo(n).file_size for n in float_entries]
print('num data entries:', len(float_entries))
print('sum data bytes:', sum(sizes))
print('max entry:', max(sizes), 'min:', min(sizes))
# The big in_proj_weight (7680,2560) fp32 = 78,643,200 bytes
print('expected in_proj_weight bytes fp32:', 7680*2560*4)
print('expected in_proj_weight bytes fp16:', 7680*2560*2)
big = sorted(sizes, reverse=True)[:5]
print('top5 entry sizes:', big)
