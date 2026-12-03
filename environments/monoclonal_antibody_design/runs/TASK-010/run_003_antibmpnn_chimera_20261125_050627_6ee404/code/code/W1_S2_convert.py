#!/usr/bin/env python3
"""W1_S2: convert DiffAb designed PDBs -> chimera-bench prediction .pt files.

For each complex: take the designed H_CDR3 PDB (DiffAb output, Chothia-numbered),
extract predicted H3 CA coords + sequence in the IMGT numbering used by complex_features
indices, Kabsch-align the framework CA (non-H3 heavy positions) into the native complex
frame, and write the .pt contract validated in P4.
"""
import json, os, sys
import numpy as np
import torch
import torch.serialization, numpy.core.multiarray as _mm
for _g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
           np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType, np.dtypes.Int32DType,
           np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try: torch.serialization.add_safe_globals([_g])
    except Exception: pass

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
FEAT_DIR = os.path.join(ROOT, "inputs_external/chimera_data/complex_features")
DESIGN_DIR = os.path.join(ROOT, "runs_w1_v2/diffab_design")
OUT_DIR = os.path.join(ROOT, "runs_w1_v2/predictions")

SEQ3TO1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I',
           'LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def parse_chains(pdb_path):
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

maps = json.load(open(os.path.join(ROOT, "prep/mapping_tables.json")))
os.makedirs(OUT_DIR, exist_ok=True)
report = {"converted": [], "failed": []}

for cid, m in maps.items():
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
        # choose designed chain by alignment score of its sequence to the native variable-domain sequence
        native_var_seq = h_seq_full[:n_var]
        def chain_score(ch):
            sq = ''.join(SEQ3TO1.get(r[1], 'X') for r in chains[ch])
            mp = align_designed_to_native(sq, native_var_seq)
            return sum(1 for di, nj in enumerate(mp) if nj is not None and sq[di] == native_var_seq[nj])
        best = max(chains.keys(), key=chain_score)
        res_list = chains[best]
        pred_seq = "".join(SEQ3TO1.get(r[1], 'X') for r in res_list)
        pred_ca = np.asarray([[r[2], r[3], r[4]] for r in res_list], dtype=np.float64)

        # map designed residues -> native var-domain index (var prefix == full-chain index)
        mapping_var = align_designed_to_native(pred_seq, native_var_seq)
        mapping = [ (nj if nj is not None else None) for nj in mapping_var ]  # var-domain index == full-chain index for first n_var
        # build aligned arrays: for each native index take designed coords if mapped
        pred_ca_on_native = np.full_like(h_ca, np.nan)
        pred_seq_on_native = ['-'] * len(h_ca)
        n_mapped = 0
        for di, nj in enumerate(mapping):
            if nj is not None:
                pred_ca_on_native[nj] = pred_ca[di]
                pred_seq_on_native[nj] = pred_seq[di]
                n_mapped += 1
        var_mapped = sum(1 for i in range(n_var) if pred_seq_on_native[i] != '-')
        if var_mapped < 0.9 * n_var:
            raise ValueError(f"variable-domain alignment mapped only {var_mapped}/{n_var}")

        # Designed H3: residues mapping into native H3 plus any designed insertions mapped to flanks (length changes)
        mapped_to_h3 = {mapping_var[di]: di for di in range(len(mapping_var)) if mapping_var[di] is not None and mapping_var[di] in set(h3_idx.tolist())}
        # designed indices that fall between the first and last designed residue mapping to H3 (captures insertions)
        if mapped_to_h3:
            d_lo = min(mapped_to_h3.values()); d_hi = max(mapped_to_h3.values())
        else:
            d_lo = d_hi = None
        h3_full_map = all(i in pred_seq_on_native and pred_seq_on_native[i] != '-' for i in h3_idx)
        length_changed = (d_lo is not None and (d_hi - d_lo + 1) != len(h3_idx))
        if h3_full_map and not length_changed:
            pred_h3_ca = pred_ca_on_native[h3_idx]
            pred_h3_seq = "".join(pred_seq_on_native[i] for i in h3_idx)
        elif d_lo is not None:
            # length-changing sample: take the designed contiguous H3 span; sequence metrics compare over this span;
            # structural metrics require equal length -> provide coords only if span length == native length
            pred_h3_seq = pred_seq[d_lo:d_hi+1]
            if (d_hi - d_lo + 1) == len(h3_idx):
                pred_h3_ca = pred_ca[d_lo:d_hi+1]
            else:
                pred_h3_ca = np.full((len(pred_h3_seq), 3), np.nan, dtype=np.float64)  # no comparable coords
        else:
            raise ValueError("no designed residues map to native H3")

        fw = np.array([i for i in range(len(h_ca)) if i not in set(h3_idx.tolist())
                       and not np.isnan(pred_ca_on_native[i]).any()])
        _, R, pc, qc = kabsch(pred_ca_on_native[fw], h_ca[fw])
        if not np.isnan(pred_h3_ca).any():
            pred_h3_native = (R @ (pred_h3_ca - pc).T).T + qc
        else:
            pred_h3_native = pred_h3_ca  # length-changed: coords not comparable
        fw_rmsd = float(np.sqrt((((R @ (pred_ca_on_native[fw] - pc).T).T + qc - h_ca[fw]) ** 2).sum(1).mean()))

        out = {
            "complex_id": cid, "cdr_type": "H3",
            "pred_coords": pred_h3_native.astype(np.float32),
            "true_coords": h_ca[h3_idx].astype(np.float32),
            "pred_sequence": pred_h3_seq, "true_sequence": native_h3_seq,
            "design_score": None,
            "framework_alignment_rmsd": fw_rmsd,
            "n_mapped": n_mapped, "length_changed": length_changed, "source_pdb": designed,
        }
        torch.save(out, os.path.join(OUT_DIR, cid + ".pt"))
        report["converted"].append({"complex_id": cid, "len_h3": len(h3_idx), "len_pred_h3": len(pred_h3_seq),
                                    "length_changed": length_changed, "fw_rmsd": round(fw_rmsd, 3), "n_mapped": n_mapped})
    except Exception as e:
        report["failed"].append({"complex_id": cid, "error": f"{type(e).__name__}: {e}"})

json.dump(report, open(os.path.join(ROOT, "runs_w1_v2/convert_report.json"), "w"), indent=2)
manifest = [{"complex_id": f.replace(".pt", ""), "path": os.path.join(OUT_DIR, f),
             "bytes": os.path.getsize(os.path.join(OUT_DIR, f))}
            for f in sorted(os.listdir(OUT_DIR)) if f.endswith(".pt")]
json.dump(manifest, open(os.path.join(OUT_DIR, "manifest.json"), "w"), indent=2)
print(json.dumps({"converted": len(report["converted"]), "failed": len(report["failed"])}))
if report["failed"][:3]:
    print("sample failures:", report["failed"][:3])
