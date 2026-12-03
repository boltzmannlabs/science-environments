import zipfile
z = zipfile.ZipFile('ckpts/igdesign_acvr2b_holdout.ckpt')
names = z.namelist()
pkls = [n for n in names if n.endswith('.pkl')]
print('pkl entries:', pkls)
for n in pkls:
    print(' ', n, z.getinfo(n).file_size)
# non-data entries
other = [n for n in names if not n.startswith('test_igdesign/data/')]
print('other entries:', other)
