import math
def ha(path, chain):
    out=[]
    with open(path) as f:
        for line in f:
            if line.startswith('ATOM') and line[21]==chain:
                seg=line[30:54]
                try:
                    x,y,z=map(float,seg.split())
                    out.append((int(line[22:26].strip()),x,y,z))
                except Exception:
                    pass
    return out
A=ha('4ZQK.pdb','A'); B=ha('4ZQK.pdb','B')
print('A atoms:',len(A),'B atoms:',len(B))
if A and B:
    # min distance between chains
    import itertools
    # coarse: grid not needed, n~800x800=640k dists is fine
    best=min((math.dist(a[1:],b[1:]),a[0],b[0]) for a in A for b in B)
    print('min dist:',best)
