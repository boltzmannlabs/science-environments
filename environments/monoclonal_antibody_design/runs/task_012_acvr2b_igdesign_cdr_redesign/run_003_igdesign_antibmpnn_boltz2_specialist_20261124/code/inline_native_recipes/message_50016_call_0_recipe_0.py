p='code/build_harness_v2.py'
s=open(p).read()
s=s.replace('''def coords_for(res, chain, seq_idx=None, need_all=True):
    keys = chain_keys(res, chain)
    out = []
    for i, k in enumerate(keys):
        if seq_idx is not None and i not in seq_idx:
            continue''','''def coords_for(res, chain, pred=None):
    keys = chain_keys(res, chain)
    out = []
    for i, k in enumerate(keys):
        if pred is not None and not pred(i):
            continue''')
s=s.replace('''        at = res[k]["atoms"]
        if all(a in at for a in ATOMS):
            out.extend(at[a] for a in ATOMS)
        elif not need_all:
            out.extend(at[a] for a in ATOMS if a in at)
    return out''','''        at = res[k]["atoms"]
        if all(a in at for a in ATOMS):
            out.extend(at[a] for a in ATOMS)
    return out''')
s=s.replace('''        Pm = coords_for(mod, mh, idx.__contains__)
        Qr = coords_for(ref, rh, idx.__contains__)''','''        Pm = coords_for(mod, mh, lambda i, s=idx: i in s)
        Qr = coords_for(ref, rh, lambda i, s=idx: i in s)''')
open(p,'w').write(s)
print('patched template')
