# Rewrite W1_S2 to map designed PDB -> IMGT variable-domain numbering via sequence alignment of
# designed chain (112 vars) against feature numbering seq; align by residue number from DiffAb Chothia output
# Simpler robust approach: match designed heavy chain to native FULL heavy sequence (199) using
# pairwise alignment (Bio.Align from struct-filter env? check biopython), take designed H3 region = positions where
# feature mask==2 (indices 96..100 in var domain = absolute 96..100 since var domain at array start).
# DiffAb output is Chothia-numbered (renumber_antibody) with H_CDR3 saved; the H3 CA order = residue order in file.
p='code/W1_S2_convert.py'
s=open(p).read()
old_start=s.index('def parse_chains')
old_end=s.index('maps = json.load(open(os.path.join(ROOT, "prep/mapping_tables.json")))')
new_block='''def parse_chains(pdb_path):
    """Return {chain: [((resseq,icode), resname, x,y,z)]} for CA atoms, first model, in file order."""
    chains = {}
    for line in open(pdb_path):
        if line.startswith('ENDMDL'):
            break
        if not (line.startswith('ATOM') and line[12:16].strip() == 'CA'):
            continue
        ch = line[21]
        chains.setdefault(ch, []).append(((int(line[22:26]), line[26].strip()), line[17:20].strip(),
                                          float(line[30:38]), float(line[38:46]), float(line[46:54])))
    return chains

def kabsch(P, Q):
    Pc = P - P.mean(0); Qc = Q - Q.mean(0)
    H = Pc.T @ Qc
    U, S, Vt = np.linalg.svd(H)
    R = Vt.T @ U.T
    if np.linalg.det(R) < 0:
        Vt[-1] *= -1; R = Vt.T @ U.T
    Pal = (R @ Pc.T).T + Q.mean(0)
    return float(np.sqrt(((Pal - Q) ** 2).sum(1).mean())), R, P.mean(0), Q.mean(0)

def align_designed_to_native(design_seq, native_seq):
    """Simple global alignment (Needleman-Wunsch, BLOSUM-ish match=1 mismatch=-1 gap=-2).
    Returns list mapping design index -> native index (or None)."""
    n, m = len(design_seq), len(native_seq)
    GAP = -2
    S = np.zeros((n+1, m+1), dtype=np.int32)
    ptr = np.zeros((n+1, m+1), dtype=np.int8)
    S[:,0] = np.arange(n+1)*GAP; S[0,:] = np.arange(m+1)*GAP
    for i in range(1,n+1):
        for j in range(1,m+1):
            diag = S[i-1,j-1] + (1 if design_seq[i-1]==native_seq[j-1] else -1)
            up = S[i-1,j]+GAP; left = S[i,j-1]+GAP
            best = max(diag,up,left)
            S[i,j]=best
            ptr[i,j] = 1 if best==diag else (2 if best==up else 3)
    i,j=n,m; mapping=[None]*n
    while i>0 and j>0:
        if ptr[i,j]==1:
            mapping[i-1]=j-1; i-=1; j-=1
        elif ptr[i,j]==2: i-=1
        else: j-=1
    return mapping

'''
s=s[:old_start]+new_block+s[old_end:]
# Replace per-complex body
old_body_start=s.index('for cid, m in maps.items():')
old_body_end=s.index('json.dump(report, open(os.path.join(ROOT, "runs_w1_v2/convert_report.json"), "w"), indent=2)')
new_body='''for cid, m in maps.items():
    try:
        feat = torch.load(os.path.join(FEAT_DIR, cid + ".pt"), map_location="cpu")
        h_ca = np.asarray(feat["heavy_ca_coords"], dtype=np.float64)
        h_seq_full = feat["heavy_sequence"]
        masks = feat["cdr_masks"]["imgt"]
        h_mask = np.asarray(masks["heavy"])
        h3_idx = np.where(h_mask == 2)[0]
        native_h3_seq = "".join(h_seq_full[i] for i in h3_idx)
        n_var = len(h_mask)

        cdir = os.path.join(DESIGN_DIR, cid, "codesign_single_h3")
        designed = None
        for root, _, files in os.walk(cdir):
            if "H_CDR3" in root and "0000.pdb" in files:
                designed = os.path.join(root, "0000.pdb"); break
        if designed is None:
            raise FileNotFoundError("no designed 0000.pdb under " + cdir)

        chains = parse_chains(designed)
        # choose designed chain matching native FULL heavy length
        native_h_len = len(h_ca)
        best = min(channels := list(chains.keys()), key=lambda ch: abs(len(chains[ch]) - native_h_len))
        res_list = chains[best]
        pred_seq = "".join(SEQ3TO1.get(r[1], 'X') for r in res_list)
        pred_ca = np.asarray([[r[2], r[3], r[4]] for r in res_list], dtype=np.float64)

        # map designed residues -> native full-chain index
        mapping = align_designed_to_native(pred_seq, h_seq_full)
        # build aligned arrays: for each native index take designed coords if mapped
        pred_ca_on_native = np.full_like(h_ca, np.nan)
        pred_seq_on_native = ['-'] * len(h_ca)
        n_mapped = 0
        for di, nj in enumerate(mapping):
            if nj is not None:
                pred_ca_on_native[nj] = pred_ca[di]
                pred_seq_on_native[nj] = pred_seq[di]
                n_mapped += 1
        if n_mapped < 0.8 * len(h_ca):
            raise ValueError(f"alignment mapped only {n_mapped}/{len(h_ca)} residues")

        pred_h3_ca = pred_ca_on_native[h3_idx]
        if np.isnan(pred_h3_ca).any():
            raise ValueError("H3 residues not fully mapped by alignment")
        pred_h3_seq = "".join(pred_seq_on_native[i] for i in h3_idx)

        fw = np.array([i for i in range(len(h_ca)) if i not in set(h3_idx.tolist())
                       and not np.isnan(pred_ca_on_native[i]).any()])
        _, R, pc, qc = kabsch(pred_ca_on_native[fw], h_ca[fw])
        pred_h3_native = (R @ (pred_h3_ca - pc).T).T + qc
        fw_rmsd = float(np.sqrt((((R @ (pred_ca_on_native[fw] - pc).T).T + qc - h_ca[fw]) ** 2).sum(1).mean()))

        out = {
            "complex_id": cid, "cdr_type": "H3",
            "pred_coords": pred_h3_native.astype(np.float32),
            "true_coords": h_ca[h3_idx].astype(np.float32),
            "pred_sequence": pred_h3_seq, "true_sequence": native_h3_seq,
            "design_score": None,
            "framework_alignment_rmsd": fw_rmsd,
            "n_mapped": n_mapped, "source_pdb": designed,
        }
        torch.save(out, os.path.join(OUT_DIR, cid + ".pt"))
        report["converted"].append({"complex_id": cid, "len_h3": len(h3_idx), "fw_rmsd": round(fw_rmsd, 3),
                                    "n_mapped": n_mapped})
    except Exception as e:
        report["failed"].append({"complex_id": cid, "error": f"{type(e).__name__}: {e}"})

'''
s=s[:old_body_start]+new_body+s[old_body_end:]
open(p,'w').write(s)
print('rewritten')
