import zipfile
z = zipfile.ZipFile('ckpts/igdesign_acvr2b_holdout.ckpt')
infos = z.infolist()
total_uncomp = sum(i.file_size for i in infos)
total_comp = sum(i.compress_size for i in infos)
print('entries:', len(infos))
print('total uncompressed:', total_uncomp, '=', total_uncomp/1e9, 'GB')
print('total compressed:', total_comp, '=', total_comp/1e9, 'GB')
import os
print('file size:', os.path.getsize('ckpts/igdesign_acvr2b_holdout.ckpt'))
bad = z.testzip()
print('testzip first bad entry:', bad)
