p='code/evaluate_cells.py'
s=open(p).read()
s=s.replace("            vh = vh[:a] + cdrs[r] + vh[b:]","            vh = vh[:a] + cdrs[r] + vh[b+1:]")
open(p,'w').write(s)
print('patched embed_vh')
