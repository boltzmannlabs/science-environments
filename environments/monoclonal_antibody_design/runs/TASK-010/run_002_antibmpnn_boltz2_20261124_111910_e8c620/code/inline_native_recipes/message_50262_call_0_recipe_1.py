p='code/P4_converter_build.py'
s=open(p).read()
anchor='sys.path.insert(0, os.path.join(REPO, "baselines"))'
add='sys.path.insert(0, os.path.join(ROOT, "work/benchmark_shim"))\nsys.path.insert(0, REPO)\n'+anchor
s=s.replace(anchor, add, 1)
open(p,'w').write(s)
print('path patched')
