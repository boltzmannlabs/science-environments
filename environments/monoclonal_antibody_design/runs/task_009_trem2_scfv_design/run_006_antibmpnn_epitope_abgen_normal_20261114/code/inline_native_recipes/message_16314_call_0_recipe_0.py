# Parse both CIFs: chain inventory + sequences + B-factor (plddt) profiles
import re
def parse_cif(path):
    # minimal atom_site parser for ModelCIF/ESMFold outputs
    lines = open(path, errors='replace').read().splitlines()
    hdr = []
    i = 0
    rows = []
    while i < len(lines):
        if lines[i].strip() == 'loop_':
            j = i+1; cols = []
            while j < len(lines) and lines[j].strip().startswith('_'):
                cols.append(lines[j].strip()); j += 1
            if '_atom_site.group_PDB' in cols:
                idx = {c:k for k,c in enumerate(cols)}
                while j < len(lines) and not lines[j].strip().startswith(('loop_','_','#','data_')):
                    t = lines[j].split()
                    if len(t) >= len(cols):
                        rows.append((t, cols))
                    j += 1
                i = j; continue
        i += 1
    return rows

for f in ['ref_esmfold.cif','ref_boltz2.cif']:
    print("="*20, f)
    rows = parse_cif(f)
    print("atom rows:", len(rows))
    from collections import OrderedDict, defaultdict
    chains = OrderedDict()
    for t, cols in rows:
        idx = {c:k for k,c in enumerate(cols)}
        ch = t[idx['_atom_site.label_asym_id']]
        comp = t[idx['_atom_site.label_comp_id']]
        seqid = t[idx['_atom_site.label_seq_id']]
        bfac = t[idx['_atom_site.B_factor']] if '_atom_site.B_factor' in idx else (t[idx.get('_atom_site.pdbx_ptm_probability','')] if '_atom_site.pdbx_ptm_probability' in idx else None)
        if ch not in chains: chains[ch] = []
        chains[ch].append((seqid, comp, bfac))
    for ch, res in chains.items():
        # unique by seqid
        seen = OrderedDict()
        for seqid, comp, bfac in res:
            if seqid not in seen: seen[seqid] = (comp, bfac)
        print(f"chain {ch}: {len(seen)} residues, first={list(seen.items())[:2]}")
        # bfactor stats
        bs = [float(v[1]) for v in seen.values() if v[1] not in (None,'.','?')]
        if bs: print(f"  bfactor/plddt mean={sum(bs)/len(bs):.4f} min={min(bs):.3f} max={max(bs):.3f}")
