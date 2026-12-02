import zipfile, io, pickletools
from collections import Counter
z = zipfile.ZipFile('ckpts/igdesign_acvr2b_holdout.ckpt')
data = z.open('test_igdesign/data.pkl').read()
# scan for storage type names
text = data
names = Counter()
import re
for m in re.finditer(rb'FloatStorage|HalfStorage|BFloat16Storage|LongStorage|CharStorage|IntStorage|ShortStorage|ByteStorage|DoubleStorage|CPUFloatStorage|CPUHalfStorage|cuda\.HalfStorage|CUDAFloatStorage', text):
    names[m.group(0).decode()] += 1
print(names)
# also look for _rebuild_tensor_v2 count
print('rebuild_tensor_v2 count:', text.count(b'_rebuild_tensor_v2'))
print('rebuild_cuda_tensor count:', text.count(b'_rebuild_cuda_tensor'))
