p='code/build_harness_v2.py'
s=open(p).read()
s=s.replace('''def rmsd(P, Q):
    if not P:
        return None
    return math.sqrt(sum((P[k][i]-Q[k][i])**2 for k in range(len(P)) for i in range(3))/(3*len(P)))''','''def rmsd(P, Q):
    try:
        import numpy as _np
        P = _np.asarray(P, dtype=float); Q = _np.asarray(Q, dtype=float)
        if P.size == 0:
            return None
        return float(_np.sqrt(((P - Q) ** 2).sum() / P.size))
    except ImportError:
        pass
    if not P:
        return None
    return math.sqrt(sum((P[k][i]-Q[k][i])**2 for k in range(len(P)) for i in range(3))/(3*len(P)))''')
open(p,'w').write(s)
print('patched rmsd template')
