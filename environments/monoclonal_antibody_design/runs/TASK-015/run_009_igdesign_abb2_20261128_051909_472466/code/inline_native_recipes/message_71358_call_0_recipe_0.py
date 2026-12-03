import ImmuneBuilder, os, glob
p=os.path.dirname(ImmuneBuilder.__file__)
for root,dirs,files in os.walk(p):
    for f in files:
        if f.endswith(('.pkl','.pt','.bin','.h5','.npy','.ckpt')):
            fp=os.path.join(root,f); print(os.path.relpath(fp,p), os.path.getsize(fp))
