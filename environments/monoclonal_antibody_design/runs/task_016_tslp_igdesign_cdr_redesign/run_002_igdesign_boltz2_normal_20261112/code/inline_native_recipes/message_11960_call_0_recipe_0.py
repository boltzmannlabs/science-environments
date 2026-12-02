import zipfile
for fn in ['ckpts/igdesign_acvr2b_holdout.ckpt','ckpts/igmpnn_acvr2b_holdout.ckpt']:
    z = zipfile.ZipFile(fn)
    infos = z.infolist()
    print(f'=== {fn}: {len(infos)} entries ===')
    for i in infos[:15]:
        print(f'  {i.filename}  compressed={i.compress_size}  uncompressed={i.file_size}')
    if len(infos) > 15: print('  ...')
