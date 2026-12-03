"""Phase-3 evaluation library (pure CPU, numpy).

Declared implementations (USalign/TMscore binary and pip dockq NOT available on host;
checked and recorded in environment_check.json):
  - TM-score: tm_align_style_fragment_seed_iterative_v1 (per Zhang & Skolnick 2005
    TM-align-style fragment-seed superposition maximizing TM-score), correspondence fixed
    by the declared ordinal/token mapping, normalized by native reference length.
  - lDDT: agreement-to-reference lDDT (Mariani et al. 2013), inclusion radius 15.0 A,
    thresholds 0.5/1/2/4 A. NOT pLDDT.
  - DockQ: dockq_reimpl_basu_wallner_2016_v1 (Fnat residue-level <=5.0 A; iRMS over
    backbone N,CA,C,O of interface residues (any heavy atom <=10 A in native) after
    optimal interface superposition; LRMSD receptor-backbone superposition then ligand
    backbone RMSD; DockQ = Fnat/(1+(iRMS/1.5)^2)/(1+(LRMS/2.5)^2)).
"""
import numpy as np

AA3TO1 = {
    'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
    'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
    'THR':'T','TRP':'W','TYR':'Y','VAL':'V','MSE':'M','SEC':'U','PYL':'O',
}
BACKBONE = ('N', 'CA', 'C', 'O')


def parse_pdb(path):
    """Parse ATOM/HETATM rows (first altloc only) -> {chain: [ (token, resname, {atom: xyz}) ]}.
    Hydrogens excluded by element column / name heuristic. Standard-AAs only kept for
    sequence metrics; nonstandard resnames recorded separately."""
    chains = {}
    seen = {}
    nonstd = []
    with open(path) as f:
        for line in f:
            if not line.startswith(('ATOM', 'HETATM')):
                continue
            alt = line[16]
            if alt not in (' ', 'A'):
                continue
            name = line[12:16].strip()
            resn = line[17:20].strip()
            ch = line[21]
            try:
                seq = int(line[22:26])
            except ValueError:
                continue
            ic = line[26] if line[26] != ' ' else ''
            el = line[76:78].strip().upper()
            if el == 'H' or el == 'D' or (not el and (name.startswith('H') or (name[:1].isdigit() and len(name) > 1 and name[1] == 'H'))):
                continue
            x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            key = (ch, seq, ic)
            if key not in seen:
                seen[key] = len(chains.setdefault(ch, []))
                chains[ch].append((f"{seq}{ic}", resn, {}))
                if resn not in AA3TO1:
                    nonstd.append((ch, f"{seq}{ic}", resn))
            chains[ch][seen[key]][2][name] = (x, y, z)
    return chains, nonstd


def chain_seq(residues):
    out = []
    for tok, rn, _ in residues:
        out.append(AA3TO1.get(rn, 'X'))
    return ''.join(out)


def get_ca(residues, idxs):
    pts = []
    ok = []
    for i in idxs:
        a = residues[i][2].get('CA')
        if a is not None:
            pts.append(a); ok.append(i)
    return np.asarray(pts, dtype=np.float64), ok


def get_atoms(residues, idxs, names=None):
    """Return (coords, atom_keys) for residues idxs; atom_keys=(res_idx, atom_name)."""
    coords, keys = [], []
    for i in idxs:
        for an, xyz in sorted(residues[i][2].items()):
            if names is not None and an not in names:
                continue
            coords.append(xyz); keys.append((i, an))
    return np.asarray(coords, dtype=np.float64), keys


def kabsch(P, Q):
    """Rotation+translation minimizing RMSD of P onto Q. Returns (R, t) with x' = x@R.T + t."""
    pc, qc = P.mean(0), Q.mean(0)
    H = (P - pc).T @ (Q - qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    return R, qc - pc @ R.T


def rmsd(X, Y):
    return float(np.sqrt(np.mean(np.sum((X - Y) ** 2, axis=1))))


def tm_score(model, ref, L_norm, seed_lens=(4, 8, 12), max_iter=30):
    """TM-align-style fragment-seed iterative superposition; correspondence fixed.
    Returns (tm, R, t). TM normalized by L_norm (native reference length)."""
    n = len(model)
    if n < 4:
        return 0.0, None, None
    d0 = 1.24 * (max(L_norm, 15) - 15) ** (1.0 / 3.0) - 1.8
    d0 = max(d0, 0.5)

    def full_tm(R, t):
        D = model @ R.T + t - ref
        d2 = np.sum(D * D, axis=1)
        return float(np.sum(1.0 / (1.0 + d2 / (d0 * d0))))

    best = (-1.0, None, None)
    seed_sets = [list(range(n))]  # global seed
    step = max(1, (n - 4) // 24)
    for sl in seed_lens:
        for s in range(0, max(1, n - sl + 1), step):
            seed_sets.append(list(range(s, min(n, s + sl))))
    for seed in seed_sets:
        if len(seed) < 3:
            continue
        idx = list(seed)
        R = t = None
        for _ in range(max_iter):
            P, _ = get_ca([], [])  # placeholder no-op
            mp = model[idx]; rq = ref[idx]
            R, t = kabsch(mp, rq)
            D = model @ R.T + t - ref
            d = np.sqrt(np.sum(D * D, axis=1))
            cutoff = 6.5 if len(idx) < n // 2 else d0 + 2.0
            new = np.where(d < cutoff)[0].tolist()
            if len(new) < 4:
                break
            if new == idx:
                break
            idx = new
        sc = full_tm(R, t)
        if sc > best[0]:
            best = (sc, R, t)
    return best[0], best[1], best[2]


# ---------- lDDT ----------
def build_lddt_reference(ref_atoms):
    """ref_atoms: list of (res_idx, atom_name, xyz). Returns (i_idx, j_idx, d_ref)
    for all inter-residue pairs (i<j) with d <= 15 A. Chunked."""
    n = len(ref_atoms)
    X = np.asarray([a[2] for a in ref_atoms], dtype=np.float64)
    res = np.asarray([a[0] for a in ref_atoms], dtype=np.int32)
    ii, jj, dd = [], [], []
    chunk = 512
    for s in range(0, n, chunk):
        e = min(n, s + chunk)
        D = np.sqrt(np.sum((X[s:e, None, :] - X[None, :, :]) ** 2, axis=2))
        mask = (D <= 15.0)
        r = np.arange(s, e)
        a, b = np.nonzero(mask)
        m = (r[a] < b) & (res[r[a]] != res[b])
        ii.append(r[a][m]); jj.append(b[m]); dd.append(D[a, b][m] if False else D[mask][m] if False else None)
        # recompute cleanly (D[a,b]):
        dd[-1] = D[a[m], b[m]]
    return np.concatenate(ii), np.concatenate(jj), np.concatenate(dd)


def lddt_from_pairs(model_coords_or_none, i_idx, j_idx, d_ref, atom_res, thresholds=(0.5, 1.0, 2.0, 4.0)):
    """model_coords_or_none: array aligned to reference atom indexing (NaN where absent).
    Returns (global_lddt, per_residue_dict)."""
    valid = ~np.isnan(model_coords_or_none[:, 0])
    m = valid[i_idx] & valid[j_idx]
    out = {}
    gi, gj, gd = i_idx[m], j_idx[m], d_ref[m]
    if len(gd) == 0:
        return None, {}
    X = model_coords_or_none
    dm = np.linalg.norm(X[gi] - X[gj], axis=1)
    acc = np.zeros(len(gd))
    for th in thresholds:
        acc += (np.abs(dm - gd) < th).astype(float)
    acc /= len(thresholds)
    # global
    g = float(acc.mean())
    # per residue (assigned to atom i's residue)
    for k in range(len(gd)):
        r = atom_res[gi[k]]
        out.setdefault(int(r), []).append(acc[k])
    per_res = {r: float(np.mean(v)) for r, v in out.items()}
    return g, per_res


# ---------- DockQ ----------
def residue_contact_pairs(chA_res, chL_res, cutoff=5.0, names=None):
    """Heavy-atom residue-level contacts between two residue lists. Returns set of (iA, iL)."""
    XA, kA = get_atoms(chA_res, range(len(chA_res)), names=None)
    XL, kL = get_atoms(chL_res, range(len(chL_res)), names=None)
    resA = np.asarray([k[0] for k in kA]); resL = np.asarray([k[0] for k in kL])
    pairs = set()
    chunk = 256
    for s in range(0, len(XA), chunk):
        D = np.sqrt(np.sum((XA[s:s + chunk, None, :] - XL[None, :, :]) ** 2, axis=2))
        a, b = np.nonzero(D <= cutoff)
        for aa, bb in zip(resA[s + a] if False else resA[np.arange(s, min(len(XA), s + chunk))[a]],
                          resL[b]):
            pairs.add((int(aa), int(bb)))
    return pairs


def interface_residues(chA_res, chL_res, cutoff=10.0):
    """Residues with any heavy atom within cutoff across the interface (native definition)."""
    XA, kA = get_atoms(chA_res, range(len(chA_res)))
    XL, kL = get_atoms(chL_res, range(len(chL_res)))
    resA = sorted({k[0] for k in kA}); resL = sorted({k[0] for k in kL})
    setA, setL = set(), set()
    for s in range(0, len(XA), 256):
        D = np.sqrt(np.sum((XA[s:s + 256, None, :] - XL[None, :, :]) ** 2, axis=2))
        a, b = np.nonzero(D <= cutoff)
        for aa in resA_range(kA, s, a):
            setA.add(aa)
        for bb in {kL[x][0] for x in b}:
            setL.add(bb)
    return sorted(setA), sorted(setL)


def resA_range(kA, s, a):
    return {kA[s + int(x)][0] for x in a}


def dockq_components(natA, natL, modA, modL, mapL_nat2mod):
    """natA/natL: native receptor/ligand residue lists; modA/modL: model lists;
    mapL_nat2mod: native ligand residue idx -> model idx (or None)."""
    # Fnat (residue-level, <=5 A)
    nat_contacts = residue_contact_pairs(natA, natL, 5.0)
    mod_contacts = residue_contact_pairs(modA, modL, 5.0)
    common = 0
    for (ia, il) in nat_contacts:
        im = mapL_nat2mod.get(il)
        if im is not None and (ia, im) in mod_contacts:
            common += 1
    fnat = common / len(nat_contacts) if nat_contacts else None
    # interface residues from native
    ia_set, il_set = interface_residues(natA, natL, 10.0)
    # iRMS: backbone of interface residues, superpose model onto native
    def bb(res_list, idxs):
        return get_atoms(res_list, idxs, names=set(BACKBONE))
    nA_bb, _ = bb(natA, ia_set)
    mL_idx = [mapL_nat2mod.get(i) for i in il_set]
    mL_idx = [i for i in mL_idx if i is not None]
    mL_bb, _ = bb(modL, mL_idx)
    nL_bb, _ = bb(natL, il_set)
    # need equal counts: intersect by min length via correspondence-preserving trim
    k = min(len(nL_bb), len(mL_bb))
    R, t = kabsch(np.vstack([mL_bb[:k], ]), np.vstack([nL_bb[:k], ])) if k >= 3 else (None, None)
    if R is None:
        irms = None
    else:
        # proper: superpose using receptor+ligand interface backbone together
        pass
    # Full interface superposition: concatenate A-interface + L-interface backbones
    nI = np.vstack([nA_bb, nL_bb])
    mA_bb, _ = bb(modA, ia_set)  # receptor same indexing
    kA2 = min(len(nA_bb), len(mA_bb))
    mI = np.vstack([mA_bb[:kA2], mL_bb[:k]])
    nI2 = np.vstack([nA_bb[:kA2], nL_bb[:k]])
    if len(mI) >= 3:
        R, t = kabsch(mI, nI2)
        irms = rmsd(mI @ R.T + t, nI2)
    else:
        irms = None
    # LRMSD: superpose model receptor backbone onto native receptor backbone, RMSD ligand bb
    nrec, _ = bb(natA, range(len(natA)))
    mrec, _ = bb(modA, range(len(modA)))
    kn = min(len(nrec), len(mrec))
    R2, t2 = kabsch(mrec[:kn], nrec[:kn])
    nlig, _ = bb(natL, range(len(natL)))
    mlig_idx = [mapL_nat2mod.get(i) for i in range(len(natL))]
    mlig_idx = [i for i in mlig_idx if i is not None]
    mlig, _ = bb(modL, mlig_idx)
    kl = min(len(nlig), len(mlig))
    lrms = rmsd((mlig[:kl]) @ R2.T + t2, nlig[:kl])
    if fnat is None or irms is None:
        return dict(fnat=fnat, irms=irms, lrms=lrms, dockq=None,
                    n_native_contacts=len(nat_contacts))
    dockq = fnat * (1.0 / (1.0 + (irms / 1.5) ** 2)) * (1.0 / (1.0 + (lrms / 2.5) ** 2))
    return dict(fnat=fnat, irms=irms, lrms=lrms, dockq=float(dockq),
                n_native_contacts=len(nat_contacts))


# ---------- sequence alignment mapping ----------
def align_map(seq_from, seq_to):
    """Global alignment; returns list mapping index in seq_from -> index in seq_to (or None)."""
    from Bio import Align
    alner = Align.PairwiseAligner()
    alner.mode = 'global'
    alner.match_score, alner.mismatch_score = 2.0, -1.0
    alner.open_gap_score, alner.extend_gap_score = -5.0, -1.0
    aln = alner.align(seq_from, seq_to)[0]
    m = [None] * len(seq_from)
    for (a0, a1), (b0, b1) in zip(aln.aligned[0], aln.aligned[1]):
        for k in range(a1 - a0):
            m[a0 + k] = b0 + k
    return m


def consecutive_ca(residues, idxs, label=''):
    cas, ok = get_ca(residues, idxs)
    if len(cas) < 2:
        return None
    d = np.sqrt(np.sum((cas[1:] - cas[:-1]) ** 2, axis=1))
    return float(d.max())


def clash_fraction(residues, idxs, thresh=2.0):
    """Fraction of intra-window heavy-atom pairs (different residues) with d < thresh."""
    X, keys = get_atoms(residues, idxs)
    res = np.asarray([k[0] for k in keys])
    n = len(X)
    tot = 0; bad = 0
    for s in range(0, n, 256):
        D = np.sqrt(np.sum((X[s:s + 256, None, :] - X[None, :, :]) ** 2, axis=2))
        a, b = np.nonzero(D < thresh)
        for aa, bb in zip(a, b):
            ia = s + int(aa); ib = int(bb)
            if ia < ib and res[ia] != res[ib]:
                tot += 1; bad += 1
        # count total pairs once below
    if tot == 0:
        # total pairs among different residues
        tot = int(np.sum(res[:, None] != res[None, :]) // 2)
    return (bad / tot if tot else 0.0), bad, tot
