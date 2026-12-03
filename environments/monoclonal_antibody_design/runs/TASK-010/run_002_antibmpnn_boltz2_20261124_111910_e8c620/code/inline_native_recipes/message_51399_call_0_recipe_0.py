# Handle length-changing designs: if H3 not fully mapped due to loop-length change, extract designed H3 directly
# from the DiffAb H_CDR3 patch region (between conserved Cys104/Trp118 motif boundaries are unknown without numbering),
# so instead: align with permissive local handling -> if exactly one unmapped run inside H3 and lengths differ, map
# remaining H3 positions proportionally and flag length_changed=True (sequence metrics over min-length prefix compare NOT valid;
# CHIMERA aar() computes matches/len over given strings, harness compares pred_seq vs true_seq directly -> provide designed H3 string as sampled).
# Simplest faithful approach: use the DiffAb metadata 'items' patch anchor: the generated aa for H_CDR3 region is contiguous
# in designed PDB between the framework anchors. We take designed residues mapping to native H3 +/- extend to cover
# inserted residues (design positions that map into H3 flanks).
p='code/W1_S2_convert.py'
s=open(p).read()
old="""        pred_h3_ca = pred_ca_on_native[h3_idx]
        if np.isnan(pred_h3_ca).any():
            raise ValueError("H3 residues not fully mapped by alignment")
        pred_h3_seq = "".join(pred_seq_on_native[i] for i in h3_idx)"""
new="""        # Designed H3: residues mapping into native H3 plus any designed insertions mapped to flanks (length changes)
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
            raise ValueError("no designed residues map to native H3")"""
s=s.replace(old,new)
# after fw alignment, guard NaN coords: skip frame transform for NaN rows; store flag
s=s.replace("""        _, R, pc, qc = kabsch(pred_ca_on_native[fw], h_ca[fw])
        pred_h3_native = (R @ (pred_h3_ca - pc).T).T + qc""",
"""        _, R, pc, qc = kabsch(pred_ca_on_native[fw], h_ca[fw])
        if not np.isnan(pred_h3_ca).any():
            pred_h3_native = (R @ (pred_h3_ca - pc).T).T + qc
        else:
            pred_h3_native = pred_h3_ca  # length-changed: coords not comparable""")
s=s.replace('''            "n_mapped": n_mapped, "source_pdb": designed,''',
'''            "n_mapped": n_mapped, "length_changed": length_changed, "source_pdb": designed,''')
s=s.replace('''        report["converted"].append({"complex_id": cid, "len_h3": len(h3_idx), "fw_rmsd": round(fw_rmsd, 3),
                                    "n_mapped": n_mapped})''',
'''        report["converted"].append({"complex_id": cid, "len_h3": len(h3_idx), "len_pred_h3": len(pred_h3_seq),
                                    "length_changed": length_changed, "fw_rmsd": round(fw_rmsd, 3), "n_mapped": n_mapped})''')
open(p,'w').write(s)
print('length-change handling added')
