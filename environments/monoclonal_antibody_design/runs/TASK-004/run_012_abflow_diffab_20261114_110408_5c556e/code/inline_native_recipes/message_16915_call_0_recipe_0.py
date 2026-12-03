import numpy as np

def parse(pdb, chains):
    ca = {}
    for l in open(pdb):
        if l.startswith('ATOM') and l[12:16].strip() == 'CA':
            ch = l[21]
            if ch in chains:
                ca.setdefault(ch, []).append((float(l[30:38]), float(l[38:46]), float(l[46:54])))
    return {c: np.array(v) for c, v in ca.items()}

nat = parse('run_5bv7_abflow/reference/native_5bv7.pdb', set('ABC'))
mod = parse('run_5bv7_abflow/gen_1shot/5bv7_h3_000.pdb', set('ABC'))
for c in ['A','B','C']:
    print(c, 'native n=', len(nat[c]), 'model n=', len(mod[c]),
          'centroid dist=', round(float(np.linalg.norm(nat[c].mean(0)-mod[c].mean(0))),2))
# H3 residues: native heavy chain C positions 95-113 (0-based within chain)
h3n = nat['C'][95:114]; h3m = mod['C'][95:114]
print('H3 centroid dist:', round(float(np.linalg.norm(h3n.mean(0)-h3m.mean(0))),2))
print('antigen chain A identical coords?', np.allclose(nat['A'], mod['A']))
