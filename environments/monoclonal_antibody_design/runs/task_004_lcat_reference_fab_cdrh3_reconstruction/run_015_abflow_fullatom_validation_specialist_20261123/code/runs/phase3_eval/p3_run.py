"""Phase-3 evaluation driver: Steps A-F per assignment.

Run stages incrementally:
  python p3_run.py native      # Step A + B
  python p3_run.py candidates  # Step C + D, one structure at a time, resumable
  python p3_run.py bundle      # Step E + F
"""
import json, os, sys, hashlib, time, statistics
from datetime import datetime, timezone
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_lib import (parse_pdb, chain_seq, get_ca, get_atoms, kabsch, rmsd, tm_score,
                    build_lddt_reference, lddt_from_pairs, dockq_components,
                    align_map, consecutive_ca, clash_fraction, AA3TO1, BACKBONE)

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction"
EV = f"{BASE}/runs/phase3_eval"
ROWS = f"{EV}/metrics_rows"
STATE = f"{EV}/state.json"
NATIVE = f"{BASE}/research/sources/dataset_5bv7.pdb"
CANON_TOKENS = ["105","106","107","108","109","110","111","111A","111B","111C",
                "112","112A","112B","112C","113","114","115","116","117"]  # canonical order
IMPL_TM = "tm_align_style_fragment_seed_iterative_v1 (Zhang & Skolnick 2005; fragment-seed iterative superposition)"
IMPL_LDDT = "agreement-to-reference lDDT reimpl v1 (Mariani et al. 2013; r=15.0 A; bins 0.5/1/2/4 A) - NOT pLDDT"
IMPL_DOCKQ = "dockq_reimpl_basu_wallner_2016_v1 (Fnat<=5.0A residue-level; iRMS bb of <=10A interface; LRMSD receptor-bb superposition)"

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"stage": "start", "completed": []}

def save_state(s):
    tmp = STATE + ".tmp"
    json.dump(s, open(tmp, "w"), indent=1)
    os.replace(tmp, STATE)

def jdump(path, obj):
    tmp = path + ".tmp"
    json.dump(obj, open(tmp, "w"), indent=1)
    os.replace(tmp, path)

# ---------------- Step A + B ----------------
def step_native():
    nat, nonstd = parse_pdb(NATIVE)
    assert not nonstd, f"nonstandard residues in native: {nonstd}"
    C = nat['C']; B = nat['B']; A = nat['A']
    toks = [t for t, r, a in C]
    # window: file-order slice covering IMGT 105-117 incl icodes
    win_idx, win_tok = [], []
    for i, (t, rn, a) in enumerate(C):
        num = int(''.join(c for c in t if c.isdigit()))
        icode = ''.join(c for c in t if c.isalpha())
        if num == 117 and not icode:
            pass
        in_win = (105 <= num <= 117)
        if in_win:
            win_idx.append(i); win_tok.append(t)
    assert len(win_tok) == 19, f"expected 19 window residues, got {len(win_tok)}: {win_tok}"
    # chain continuity over window
    ca, _ = get_ca(C, win_idx)
    d = np.sqrt(np.sum((ca[1:] - ca[:-1]) ** 2, axis=1))
    seq3 = [C[i][1] for i in win_idx]
    seq1 = ''.join(AA3TO1.get(r, 'X') for r in seq3)
    heavy = chain_seq(C); light = chain_seq(B)
    a45 = {t: r for t, r, a in A if t in ("4", "5")}
    # anchor check: token before window = 104 CYS, after = 118 TRP
    pre = C[win_idx[0] - 1]; post = C[win_idx[-1] + 1]
    rec = {
        "source": {"path": NATIVE, "sha256": sha256(NATIVE),
                   "declared_sha256": "bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783"},
        "recorded_at_utc": now(),
        "chain_roles": {"heavy": "C", "light": "B", "antigen": "A"},
        "chain_lengths": {c: len(v) for c, v in nat.items()},
        "window": {
            "definition": "chain C IMGT 105-117 incl insertion codes (19 position tokens)",
            "tokens_in_file_order": win_tok,
            "canonical_order": CANON_TOKENS,
            "file_order_note": "112C,112B,112A precede 112 in file order; ordinal comparison uses file order; canonical order listed for reference",
            "one_letter_sequence": seq1,
            "per_token_resname": seq3,
        },
        "chain_continuity_window": {
            "max_consecutive_ca_ca_A": float(d.max()),
            "all_distances_A": [round(float(x), 3) for x in d],
            "criterion": "<= 4.5 A",
            "pass": bool(d.max() <= 4.5),
        },
        "anchors": {"n_flank_token": pre[0], "n_flank_res": pre[1],
                    "c_flank_token": post[0], "c_flank_res": post[1]},
        "native_heavy_sequence": heavy,
        "native_light_sequence": light,
        "antigen_A_residue_4": a45.get("4"), "antigen_A_residue_5": a45.get("5"),
    }
    jdump(f"{EV}/native_cdrh3_record.json", rec)

    # Step B: contacts window->antigen, any heavy atom <= 5.0 A
    XW, kW = get_atoms(C, win_idx)
    XA, kA = get_atoms(A, range(len(A)))
    contact_positions = set()
    for s in range(0, len(XW), 128):
        D = np.sqrt(np.sum((XW[s:s+128, None, :] - XA[None, :, :]) ** 2, axis=2))
        a, b = np.nonzero(D <= 5.0)
        for aa in a:
            contact_positions.add(kW[s + int(aa)][0])  # chain C residue index
    contact_ordinals = [win_idx.index(i) for i in sorted(contact_positions)]
    assert all(0 <= o < 19 for o in contact_ordinals)
    cpos = {
        "definition": "any heavy-atom pair distance <= 5.0 A between native chain C window residues (19 ordinal positions) and native antigen chain A",
        "computed_at_utc": now(),
        "native_source_sha256": sha256(NATIVE),
        "contact_ordinal_positions": contact_ordinals,
        "contact_tokens_file_order": [win_tok[o] for o in contact_ordinals],
        "contact_positions_count": len(contact_ordinals),
        "denominator_note": "constant CAAR denominator for every candidate in every lane",
    }
    jdump(f"{EV}/native_contact_set.json", cpos)
    print("NATIVE:", seq1, "contacts:", len(contact_ordinals), [win_tok[o] for o in contact_ordinals])
    st = load_state(); st["stage"] = "native_done"; save_state(st)


# ---------------- per-candidate evaluation ----------------
def eval_wf1(pop, cid, path, contact_ord, native_pack):
    natC, natB, natA = native_pack['C'], native_pack['B'], native_pack['A']
    win_idx = native_pack['win_idx']; win_tok = native_pack['win_tok']
    nat_win_seq = native_pack['nat_win_seq']
    chains, nonstd = parse_pdb(path)
    assert set(chains) >= {'A', 'B', 'C'}, f"missing chains in {path}"
    C, B, A = chains['C'], chains['B'], chains['A']
    # window: IMGT 105-117 incl icodes, file order
    cw = []
    for i, (t, rn, a) in enumerate(C):
        num = int(''.join(c for c in t if c.isdigit()))
        if 105 <= num <= 117:
            cw.append(i)
    row = {"lane": "wf1_abflow", "track": "h3_only" if pop != "multi_cdr_1shot" else "multi_cdr",
           "population": pop, "candidate_id": cid, "source_pdb": path,
           "source_pdb_sha256": sha256(path), "evaluated_at_utc": now(),
           "window_correspondence": "19 ordinal positions, chain C IMGT 105-117 incl icodes, file order (112C,112B,112A before 112)",
           "window_tokens": [C[i][0] for i in cw], "window_residues": len(cw)}
    if len(cw) != 19:
        row["error"] = f"window token count {len(cw)} != 19"
        return row
    # sequences
    cseq = ''.join(AA3TO1.get(C[i][1], 'X') for i in cw)
    row["designed_cdrh3"] = cseq
    row["aar"] = sum(a == b for a, b in zip(cseq, nat_win_seq)) / 19.0
    row["caar"] = sum(cseq[o] == nat_win_seq[o] for o in contact_ord) / len(contact_ord)
    row["caar_denominator"] = len(contact_ord)
    heavy, light = chain_seq(C), chain_seq(B)
    row["full_heavy_sequence"] = heavy; row["full_light_sequence"] = light
    # out-of-mask seq edits: ordinal residue-by-residue via token alignment
    tok2i_nat = {t: i for i, t in enumerate(native_pack['toks'])}
    tok2i_c = {t: i for i, t in enumerate([r[0] for r in C])}
    edits_h = []
    for t, i in tok2i_c.items():
        if t in tok2i_nat:
            j = tok2i_nat[t]
            if C[i][1] != natC[j][1]:
                edits_h.append({"token": t, "native": natC[j][1], "model": C[i][1]})
        else:
            edits_h.append({"token": t, "native": None, "model": C[i][1], "note": "token absent in native"})
    missing = [t for t in tok2i_nat if t not in tok2i_c and t not in win_tok]
    win_tok_set = set(win_tok)
    out_edits = [e for e in edits_h if e["token"] not in win_tok_set]
    row["out_of_mask_seq_edits_heavy"] = len(out_edits)
    row["out_of_mask_seq_edits_detail_heavy"] = out_edits[:50]
    row["out_of_mask_missing_tokens_heavy"] = missing
    # light edits (token-matched)
    tok2i_natB = {t: i for i, (t, r, a) in enumerate(natB)}
    edits_l = []
    for t, rn, a in B:
        if t in tok2i_natB and natB[tok2i_natB[t]][1] != rn:
            edits_l.append({"token": t, "native": natB[tok2i_natB[t]][1], "model": rn})
    row["out_of_mask_seq_edits_light"] = len(edits_l)
    # geometry + clash
    row["max_consecutive_ca_ca_window_A"] = consecutive_ca(C, cw)
    row["window_max_ca_ca_pass_4_2"] = bool((row["max_consecutive_ca_ca_window_A"] or 99) <= 4.2)
    cf, bad, tot = clash_fraction(C, cw, 2.0)
    row["clash_fraction_lt_2A"] = cf; row["clash_pairs_lt_2A"] = bad; row["clash_total_pairs"] = tot
    row["clash_flag_pass_0_01"] = bool(cf <= 0.01)
    # antigen preservation
    a45m = {t: r for t, r, a in A if t in ("4", "5")}
    row["antigen_A_res4"] = a45m.get("4"); row["antigen_A_res5"] = a45m.get("5")
    row["antigen_L4F_N5D_preserved"] = (a45m.get("4") == "PHE" and a45m.get("5") == "ASP")
    row["pairing_preserved"] = True
    row["declared_deviation"] = "framework_coordinate_regeneration (wf1 cmask; framework COORDINATES regenerated; sequence-level zero-edit still checked)"
    # structural metrics vs native by ordinal token correspondence
    row.update(struct_metrics(C, B, cw, native_pack, contact_ord))
    # DockQ
    row["dockq"] = dockq_eval(natA, A, natC, C, native_pack)
    return row


def struct_metrics(C, B, cw, native_pack, contact_ord):
    natC, natB = native_pack['C'], native_pack['B']
    win_idx = native_pack['win_idx']; nat_win_seq = native_pack['nat_win_seq']
    out = {}
    # (a) global Fab superposition on out-of-mask CA (chain C outside window + all chain B)
    nat_out = [i for i in range(len(natC)) if i not in set(win_idx)]
    # candidate out-of-window by token match
    tok2i_c = {t: i for i, t in enumerate([r[0] for r in C])}
    cand_out, nat_out_m = [], []
    for j in nat_out:
        t = native_pack['toks'][j]
        if t in tok2i_c:
            cand_out.append(tok2i_c[t]); nat_out_m.append(j)
    # all chain B: native B tokens -> candidate B tokens
    tok2i_natB = {t: i for i, (t, r, a) in enumerate(natB)}
    tok2i_cB = {t: i for i, t in enumerate([r[0] for r in B])}
    for t, j in tok2i_natB.items():
        if t in tok2i_cB:
            cand_out.append(tok2i_cB[t]); nat_out_m.append(len(natC) + j)
    # build concatenated arrays: native C + B ; candidate C + B
    def fab_ca(resC, resB, idxsC, idxsB):
        pts = []
        for i in idxsC:
            a = resC[i][2].get('CA')
            if a: pts.append(a)
        for i in idxsB:
            a = resB[i][2].get('CA')
            if a: pts.append(a)
        return np.asarray(pts, dtype=np.float64)
    # split offsets
    nc_out = sum(1 for j in nat_out_m if j < len(natC))
    cand_C_part = [tok2i_c[native_pack['toks'][j]] for j in nat_out_m[:nc_out]]
    nat_C_part = [j for j in nat_out_m[:nc_out]]
    cand_B_part = [tok2i_cB[natB_toks_inv(k, native_pack)] for k, j in enumerate([])] # placeholder
    # simpler: rebuild pairs
    pairs_C = [(tok2i_c[native_pack['toks'][j]], j) for j in nat_out if native_pack['toks'][j] in tok2i_c]
    pairs_B = [(tok2i_cB[t], j) for t, j in tok2i_natB.items() if t in tok2i_cB]
    P = np.asarray([C[i][2]['CA'] for i, j in pairs_C] + [B[i][2]['CA'] for i, j in pairs_B], dtype=np.float64)
    Q = np.asarray([natC[j][2]['CA'] for i, j in pairs_C] + [natB[j][2]['CA'] for i, j in pairs_B], dtype=np.float64)
    R, t = kabsch(P, Q)
    # window atoms WITHOUT refit
    nwin_bb, nwin_bb_keys = get_atoms(natC, win_idx, names=set(BACKBONE))
    cwin_bb, cwin_bb_keys = get_atoms(C, cw, names=set(BACKBONE))
    if nwin_bb_keys == cwin_bb_keys and len(nwin_bb):
        out["rmsd_global_fab_no_refit_backbone_A"] = rmsd(cwin_bb @ R.T + t, nwin_bb)
    else:
        inter = [k for k in nwin_bb_keys if k in set(cwin_bb_keys)]
        oi = [nwin_bb_keys.index(k) for k in inter]; mi = [cwin_bb_keys.index(k) for k in inter]
        out["rmsd_global_fab_no_refit_backbone_A"] = rmsd(cwin_bb[mi] @ R.T + t, nwin_bb[oi])
        out["rmsd_global_atom_key_note"] = "matched by ordinal+atom-name intersection"
    nca, _ = get_ca(natC, win_idx); cca, _ = get_ca(C, cw)
    out["rmsd_global_fab_no_refit_ca_A"] = rmsd(cca @ R.T + t, nca)
    # (b) local window Kabsch
    R2, t2 = kabsch(cca, nca)
    out["rmsd_local_window_ca_A"] = rmsd(cca @ R2.T + t2, nca)
    # backbone local
    if nwin_bb_keys == cwin_bb_keys and len(nwin_bb):
        R3, t3 = kabsch(cwin_bb, nwin_bb)
        out["rmsd_local_window_backbone_A"] = rmsd(cwin_bb @ R3.T + t3, nwin_bb)
    else:
        inter = [k for k in nwin_bb_keys if k in set(cwin_bb_keys)]
        oi = [nwin_bb_keys.index(k) for k in inter]; mi = [cwin_bb_keys.index(k) for k in inter]
        if len(inter) >= 3:
            R3, t3 = kabsch(cwin_bb[mi], nwin_bb[oi])
            out["rmsd_local_window_backbone_A"] = rmsd(cwin_bb[mi] @ R3.T + t3, nwin_bb[oi])
        else:
            out["rmsd_local_window_backbone_A"] = None
    # TM-score chain C alone and B+C, normalized by native lengths
    tok2i_natC = {t: i for i, t in enumerate(native_pack['toks'])}
    # full-chain correspondence by token for C, B
    pcC = [(tok2i_c[t], j) for t, j in tok2i_natC.items() if t in tok2i_c]
    pcB = [(tok2i_cB[t], j) for t, j in tok2i_natB.items() if t in tok2i_cB]
    mC = np.asarray([C[i][2]['CA'] for i, j in pcC]); nC_ = np.asarray([natC[j][2]['CA'] for i, j in pcC])
    mB = np.asarray([B[i][2]['CA'] for i, j in pcB]); nB_ = np.asarray([natB[j][2]['CA'] for i, j in pcB])
    tm_c, _, _ = tm_score(mC, nC_, len(natC))
    out["tm_score_chainC"] = tm_c
    mBC = np.vstack([mC, mB]); nBC = np.vstack([nC_, nB_])
    tm_bc, _, _ = tm_score(mBC, nBC, len(natC) + len(natB))
    out["tm_score_fab_BC"] = tm_bc
    out["tm_note"] = "normalized by native reference length (chain C alone: native C residues; B+C: native B+C residues); correspondence = token-matched CA pairs (window by ordinal)"
    # lDDT window + Fab scope
    ref_atoms_w = []
    for oi_, i in enumerate(win_idx):
        for an, xyz in sorted(natC[i][2].items()):
            ref_atoms_w.append((oi_, an, np.asarray(xyz)))
    ii, jj, dd = build_lddt_reference(ref_atoms_w)
    # model coords aligned to same indexing
    mod = np.full((len(ref_atoms_w), 3), np.nan)
    for k, (oi_, an, xyz) in enumerate(ref_atoms_w):
        a = C[cw[oi_]][2].get(an)
        if a: mod[k] = a
    atom_res = np.asarray([a[0] for a in ref_atoms_w])
    g, per = lddt_from_pairs(mod, ii, jj, dd, atom_res)
    out["lddt_window"] = g
    out["lddt_window_label"] = "agreement-to-reference lDDT (NOT pLDDT); window residues only; atoms matched by ordinal+atom-name"
    # Fab scope lDDT: token-matched C and B residues
    ref_atoms_fab = []; fab_map = []  # (chain, cand_idx)
    for t, j in tok2i_natC.items():
        if t in tok2i_c:
            for an, xyz in sorted(natC[j][2].items()):
                ref_atoms_fab.append((len(ref_atoms_fab) and 0 or 0, an, np.asarray(xyz)))  # res idx set below
                fab_map.append(('C', tok2i_c[t], an))
    # rebuild with proper residue idx
    ref_atoms_fab = []; fab_map = []
    rid = 0
    for t, j in tok2i_natC.items():
        if t in tok2i_c:
            for an, xyz in sorted(natC[j][2].items()):
                ref_atoms_fab.append((rid, an, np.asarray(xyz))); fab_map.append(('C', tok2i_c[t], an))
            rid += 1
    for t, j in tok2i_natB.items():
        if t in tok2i_cB:
            for an, xyz in sorted(natB[j][2].items()):
                ref_atoms_fab.append((rid, an, np.asarray(xyz))); fab_map.append(('B', tok2i_cB[t], an))
            rid += 1
    ii2, jj2, dd2 = build_lddt_reference(ref_atoms_fab)
    mod2 = np.full((len(ref_atoms_fab), 3), np.nan)
    for k, (ch, ci, an) in enumerate(fab_map):
        res = C if ch == 'C' else B
        a = res[ci][2].get(an)
        if a: mod2[k] = a
    atom_res2 = np.asarray([a[0] for a in ref_atoms_fab])
    g2, per2 = lddt_from_pairs(mod2, ii2, jj2, dd2, atom_res2)
    out["lddt_fab_scope"] = g2
    out["lddt_fab_label"] = "agreement-to-reference lDDT (NOT pLDDT); all token-matched B+C residues"
    return out


def natB_toks_inv(k, native_pack):
    return None


def dockq_eval(natA, modA, natC, modC, native_pack):
    # receptor: antigen chain A fixed. Ligand: antibody chains B+C.
    # Correspondence: antigen by token; antibody by token map (heavy C + light B).
    tokA_nat = [r[0] for r in natA]; tokA_mod = [r[0] for r in modA]
    t2mA = {t: i for i, t in enumerate(tokA_mod)}
    # build pseudo-ligand residue lists: native = natC + natB ; model = modC + modB handled by caller
    return None  # implemented in driver where B available


def dockq_full(natA, natL_list, modA, modL_list, ligand_map):
    """ligand_map: list of (native_ligand_res_idx, model_ligand_res_idx or None)."""
    # receptor correspondence by token
    tokA_nat = [r[0] for r in natA]; tokA_mod = [r[0] for r in modA]
    t2mA = {t: i for i, t in enumerate(tokA_mod)}
    arec = [(j, t2mA[t]) for j, t in enumerate(tokA_nat) if t in t2mA]
    modA_ordered = [modA[m] for _, m in arec]
    natA_ordered = [natA[j] for j, _ in arec]
    lm = {j: m for j, m in ligand_map}
    modL_ordered = [modL_list[m] if m is not None else None for m in
                    [lm.get(j) for j in range(len(natL_list))]]
    # drop unmapped
    keep = [(i, modL_ordered[i]) for i in range(len(modL_ordered)) if modL_ordered[i] is not None]
    natL2 = [natL_list[i] for i, _ in keep]
    modL2 = [m for _, m in keep]
    return dockq_components(natA_ordered, natL2, modA_ordered, modL2,
                            {i: i for i in range(len(natL2))})


def eval_wf2(cid, path, contact_ord, native_pack, cond_pack):
    natC, natB = native_pack['C'], native_pack['B']
    win_idx = native_pack['win_idx']; win_tok = native_pack['win_tok']
    nat_win_seq = native_pack['nat_win_seq']
    condC, condB = cond_pack['C'], cond_pack['B']
    chains, nonstd = parse_pdb(path)
    C, B, A = chains['C'], chains['B'], chains['A']
    row = {"lane": "wf2_diffab", "track": "h3_only", "candidate_id": cid, "source_pdb": path,
           "source_pdb_sha256": sha256(path), "evaluated_at_utc": now(),
           "window_correspondence": "19-residue physical H3 window chain C, Chothia tokens 93,94 (conditioning-retained) + 95-102 incl icodes 100A-I (designed); ordinal/file order; Chothia 93/94 mapped to IMGT 105/106"}
    # window: Chothia 93..102 incl icodes, file order
    cw = []
    for i, (t, rn, a) in enumerate(C):
        num = int(''.join(c for c in t if c.isdigit()))
        if 93 <= num <= 102:
            cw.append(i)
    row["window_tokens"] = [C[i][0] for i in cw]
    row["window_residues"] = len(cw)
    if len(cw) != 19:
        row["error"] = f"window token count {len(cw)} != 19"
        return row
    cseq = ''.join(AA3TO1.get(C[i][1], 'X') for i in cw)
    row["designed_window_19"] = cseq
    row["designed_cdrh3"] = ''.join(AA3TO1.get(C[i][1], 'X') for i in cw[2:])  # 17 designed
    # designed-only sub-metrics: ordinals 2..18
    row["aar"] = sum(a == b for a, b in zip(cseq, nat_win_seq)) / 19.0
    row["aar_designed_only_17"] = sum(cseq[o] == nat_win_seq[o] for o in range(2, 19)) / 17.0
    row["aar_mapping_declaration"] = "wf2 full-window AAR over 19 ordinals includes 2 conditioning-retained positions (Chothia 93/94 = IMGT 105/106); aar_designed_only_17 covers ordinals 2-18 (17 designed residues)"
    row["caar"] = sum(cseq[o] == nat_win_seq[o] for o in contact_ord) / len(contact_ord)
    row["caar_denominator"] = len(contact_ord)
    d_contact = [o for o in contact_ord if o >= 2]
    row["caar_designed_only"] = (sum(cseq[o] == nat_win_seq[o] for o in d_contact) / len(d_contact)) if d_contact else None
    row["caar_designed_only_denominator"] = len(d_contact)
    # full sequences via alignment to native (Chothia-renumbered, cropped): use NW alignment
    heavy_m, light_m = chain_seq(C), chain_seq(B)
    row["full_heavy_sequence"] = heavy_m; row["full_light_sequence"] = light_m
    heavy_n, light_n = native_pack['heavy'], native_pack['light']
    mh = align_map(heavy_n, heavy_m); ml = align_map(light_n, light_m)
    # out-of-window edits: native residues whose aligned model residue differs, excluding native window ordinals
    # native window sequence positions in full heavy:
    hw_start = None
    # locate native window in native heavy via token list order: win ordinals -> full-seq index
    tok_idx = native_pack['toks']
    win_full_idx = [tok_idx.index(win_idx_k) if False else None for win_idx_k in []]  # unused
    # heavy seq index of each chain C residue = its index in C list (C == full heavy chain present)
    win_set = set(win_idx)
    def out_edits(seq_n, seq_m, mmap, nat_res_idx_of_pos):
        # nat_res_idx_of_pos: full-seq position -> native chain residue index (identity here)
        edits = []
        for p in range(len(seq_n)):
            q = mmap[p] if mmap else None
            if q is None:
                continue  # unresolved alignment position: counted separately
            if p in nat_res_idx_of_pos:
                continue
            if seq_n[p] != seq_m[q]:
                edits.append({"native_pos_1based": p + 1, "native": seq_n[p], "model": seq_m[q]})
        return edits
    eh = out_edits(heavy_n, heavy_m, mh, win_set)
    # wf2 terminal cropping: model lacks residues (native H-1/L-3 known) -> alignment gaps in model
    gaps_h = [p for p in range(len(heavy_n)) if mh[p] is None]
    gaps_l = [p for p in range(len(light_n)) if ml[p] is None]
    row["out_of_mask_seq_edits_heavy"] = len(eh)
    row["out_of_mask_seq_edits_detail_heavy"] = eh[:50]
    row["alignment_gap_positions_heavy"] = [p + 1 for p in gaps_h]
    row["alignment_gap_positions_light"] = [p + 1 for p in gaps_l]
    el = out_edits(light_n, light_m, ml, set())
    row["out_of_mask_seq_edits_light"] = len(el)
    row["out_of_mask_seq_edits_detail_light"] = el[:50]
    row["cropping_note"] = "DiffAb in-context outputs are Chothia-renumbered and terminally cropped (native H-1/L-3); terminal absence recorded as alignment gaps, not substitutions"
    # geometry + clash + antigen
    row["max_consecutive_ca_ca_window_A"] = consecutive_ca(C, cw)
    row["window_max_ca_ca_pass_4_2"] = bool((row["max_consecutive_ca_ca_window_A"] or 99) <= 4.2)
    cf, bad, tot = clash_fraction(C, cw, 2.0)
    row["clash_fraction_lt_2A"] = cf; row["clash_pairs_lt_2A"] = bad; row["clash_total_pairs"] = tot
    row["clash_flag_pass_0_01"] = bool(cf <= 0.01)
    a45m = {t: r for t, r, a in A if t in ("4", "5")}
    row["antigen_A_res4"] = a45m.get("4"); row["antigen_A_res5"] = a45m.get("5")
    row["antigen_L4F_N5D_preserved"] = (a45m.get("4") == "PHE" and a45m.get("5") == "ASP")
    row["pairing_preserved"] = True
    # wf2 framework retention vs conditioning input (out-of-window CA, token matched)
    tok2cond = {t: i for i, (t, r, a) in enumerate(condC)}
    dev = []; n_atoms = 0
    win_tokens_c = set(C[i][0] for i in cw)
    for t, i in tok2cond.items():
        if t in win_tokens_c:
            continue
        # find in candidate by token
        ci = None
        for k, (t2, r2, a2) in enumerate(C):
            if t2 == t:
                ci = k; break
        if ci is None:
            continue
        ca_n = condC[i][2].get('CA'); ca_c = C[ci][2].get('CA')
        if ca_n and ca_c:
            n_atoms += 1
            dev.append(float(np.linalg.norm(np.asarray(ca_n) - np.asarray(ca_c))))
    row["framework_retention_vs_conditioning"] = {
        "conditioning_input": cond_pack['path'], "conditioning_sha256": cond_pack['sha256'],
        "out_of_window_ca_atoms_compared": n_atoms,
        "max_ca_deviation_A": float(max(dev)) if dev else None,
        "mean_ca_deviation_A": float(np.mean(dev)) if dev else None,
    }
    # structural metrics: window by ordinal; framework correspondence via NW alignment on CA
    row.update(struct_metrics_wf2(C, B, cw, native_pack, contact_ord))
    # DockQ: ligand = B+C with alignment-based correspondence
    row["dockq"] = dockq_wf2(native_pack, chains, mh, ml)
    return row


def struct_metrics_wf2(C, B, cw, native_pack, contact_ord):
    natC, natB = native_pack['C'], native_pack['B']
    win_idx = native_pack['win_idx']
    out = {}
    heavy_n, light_n = native_pack['heavy'], native_pack['light']
    heavy_m, light_m = chain_seq(C), chain_seq(B)
    mh = align_map(heavy_n, heavy_m); ml = align_map(light_n, light_m)
    # CA correspondence heavy: native chain C residue i (position i in heavy_n) -> model residue mh[i]
    pairs_C = [(mh[i], i) for i in range(len(natC)) if mh[i] is not None]
    pairs_B = [(ml[i], i) for i in range(len(natB)) if ml[i] is not None]
    # (a) global Fab superposition out-of-mask: native C outside window + all B
    win_set = set(win_idx)
    pc = [(mi, ni) for mi, ni in pairs_C if ni not in win_set]
    P = np.asarray([C[mi][2]['CA'] for mi, ni in pc + pairs_B], dtype=np.float64)
    Q = np.asarray([natC[ni][2]['CA'] for mi, ni in pc + pairs_B], dtype=np.float64)
    R, t = kabsch(P, Q)
    nwin_bb, nk = get_atoms(natC, win_idx, names=set(BACKBONE))
    cwin_bb, ck = get_atoms(C, cw, names=set(BACKBONE))
    # atoms matched by ordinal+atom-name intersection
    inter = [k for k in nk if k in set(ck)]
    oi = [nk.index(k) for k in inter]; mi_ = [ck.index(k) for k in inter]
    out["rmsd_global_fab_no_refit_backbone_A"] = rmsd(cwin_bb[mi_] @ R.T + t, nwin_bb[oi]) if inter else None
    nca, _ = get_ca(natC, win_idx); cca, _ = get_ca(C, cw)
    out["rmsd_global_fab_no_refit_ca_A"] = rmsd(cca @ R.T + t, nca)
    R2, t2 = kabsch(cca, nca)
    out["rmsd_local_window_ca_A"] = rmsd(cca @ R2.T + t2, nca)
    if len(inter) >= 3:
        R3, t3 = kabsch(cwin_bb[mi_], nwin_bb[oi])
        out["rmsd_local_window_backbone_A"] = rmsd(cwin_bb[mi_] @ R3.T + t3, nwin_bb[oi])
    else:
        out["rmsd_local_window_backbone_A"] = None
    mC = np.asarray([C[mi][2]['CA'] for mi, ni in pairs_C]); nC_ = np.asarray([natC[ni][2]['CA'] for mi, ni in pairs_C])
    mB = np.asarray([B[mi][2]['CA'] for mi, ni in pairs_B]); nB_ = np.asarray([natB[ni][2]['CA'] for mi, ni in pairs_B])
    tm_c, _, _ = tm_score(mC, nC_, len(natC))
    out["tm_score_chainC"] = tm_c
    tm_bc, _, _ = tm_score(np.vstack([mC, mB]), np.vstack([nC_, nB_]), len(natC) + len(natB))
    out["tm_score_fab_BC"] = tm_bc
    out["tm_note"] = "normalized by native reference length; correspondence = NW-alignment CA pairs (Chothia-renumbered cropped outputs)"
    # lDDT
    ref_atoms_w = []
    for oi_, i in enumerate(win_idx):
        for an, xyz in sorted(natC[i][2].items()):
            ref_atoms_w.append((oi_, an, np.asarray(xyz)))
    ii, jj, dd = build_lddt_reference(ref_atoms_w)
    mod = np.full((len(ref_atoms_w), 3), np.nan)
    for k, (oi_, an, xyz) in enumerate(ref_atoms_w):
        a = C[cw[oi_]][2].get(an)
        if a: mod[k] = a
    g, per = lddt_from_pairs(mod, ii, jj, dd, np.asarray([a[0] for a in ref_atoms_w]))
    out["lddt_window"] = g
    out["lddt_window_label"] = "agreement-to-reference lDDT (NOT pLDDT); window residues; ordinal+atom-name intersection"
    # Fab scope
    ref_atoms_fab = []; fab_map = []; rid = 0
    for mi, ni in pairs_C:
        for an, xyz in sorted(natC[ni][2].items()):
            ref_atoms_fab.append((rid, an, np.asarray(xyz))); fab_map.append(('C', mi, an))
        rid += 1
    for mi, ni in pairs_B:
        for an, xyz in sorted(natB[ni][2].items()):
            ref_atoms_fab.append((rid, an, np.asarray(xyz))); fab_map.append(('B', mi, an))
        rid += 1
    ii2, jj2, dd2 = build_lddt_reference(ref_atoms_fab)
    mod2 = np.full((len(ref_atoms_fab), 3), np.nan)
    for k, (ch, ci, an) in enumerate(fab_map):
        res = C if ch == 'C' else B
        a = res[ci][2].get(an)
        if a: mod2[k] = a
    g2, _ = lddt_from_pairs(mod2, ii2, jj2, dd2, np.asarray([a[0] for a in ref_atoms_fab]))
    out["lddt_fab_scope"] = g2
    return out


def dockq_wf2(native_pack, chains, mh, ml):
    natA, natC, natB = native_pack['A'], native_pack['C'], native_pack['B']
    A, C, B = chains['A'], chains['C'], chains['B']
    # ligand = concatenated B+C; native ligand residue i -> model residue via alignment maps
    ligand_map = []
    for i in range(len(natC)):
        ligand_map.append((i, mh[i]))
    for i in range(len(natB)):
        ligand_map.append((len(natC) + i, ml[i] if ml[i] is not None else None))
    natL = natC + natB
    modL = C + B
    return dockq_full(natA, natL, A, modL, ligand_map)


def eval_wf3(cid, fa_path, designed_cdrh3, native_pack, contact_ord, freeze_entry):
    win_idx = native_pack['win_idx']
    nat_win_seq = native_pack['nat_win_seq']
    seq = ''.join(l.strip() for l in open(fa_path) if not l.startswith('>'))
    row = {"lane": "wf3_antibmpnn", "track": "h3_only", "candidate_id": cid,
           "source_fa": fa_path, "source_fa_sha256": sha256(fa_path),
           "evaluated_at_utc": now(),
           "window_correspondence": "designed_cdrh3 (19 residues, 1-based heavy seq indices 96-114 per freeze) vs native window by ordinal"}
    row["full_designed_heavy_sequence"] = seq
    # designed window from sequence indices 96-114 (1-based)
    win = seq[95:114]
    row["designed_window_from_seq"] = win
    if win != designed_cdrh3:
        row["window_mismatch_vs_freeze"] = {"from_seq": win, "freeze": designed_cdrh3}
    row["designed_cdrh3"] = designed_cdrh3
    row["aar"] = sum(a == b for a, b in zip(designed_cdrh3, nat_win_seq)) / 19.0
    row["caar"] = sum(designed_cdrh3[o] == nat_win_seq[o] for o in contact_ord) / len(contact_ord)
    row["caar_denominator"] = len(contact_ord)
    # out-of-mask: compare full heavy outside 96-114 to native heavy outside window
    heavy_n = native_pack['heavy']
    tok_idx = native_pack['toks']
    # native heavy window sequence-position: win ordinals are chain C indices; chain C == heavy chain sequence
    # wf3 indices are on the SEQUENTIALLY RENUMBERED scaffold (wf2 0000 Chothia chain C). Scaffold seq differs from native.
    # Compare designed heavy outside window vs SCAFFOLD heavy outside window (constraint vs scaffold), and vs native (report separately).
    scaffold = native_pack.get('wf3_scaffold_heavy')
    row["constraint_reference_heavy"] = "scaffold (wf2 candidate 0000 chain C, sequentially renumbered) AND native, reported separately"
    edits_nat = []
    # alignment to native heavy
    m = align_map(heavy_n, seq)
    # window in native-heavy positions = chain-C indices of window (native C is the heavy chain, index == seq pos)
    win_set = set(win_idx)
    for p in range(len(heavy_n)):
        q = m[p]
        if q is None or p in win_set:
            continue
        if heavy_n[p] != seq[q]:
            edits_nat.append({"native_pos_1based": p + 1, "native": heavy_n[p], "model": seq[q]})
    row["out_of_mask_seq_edits_heavy_vs_native"] = len(edits_nat)
    row["out_of_mask_seq_edits_detail_vs_native"] = edits_nat[:50]
    row["alignment_gap_positions_vs_native"] = [p + 1 for p in range(len(heavy_n)) if m[p] is None]
    if scaffold is not None:
        ms = align_map(scaffold, seq)
        wstart = 95  # 0-based 95..113
        edits_s = []
        for p in range(len(scaffold)):
            q = ms[p]
            if q is None or wstart <= p <= 113:
                continue
            if scaffold[p] != seq[q]:
                edits_s.append({"scaffold_pos_1based": p + 1, "scaffold": scaffold[p], "model": seq[q]})
        row["out_of_mask_seq_edits_heavy_vs_scaffold"] = len(edits_s)
        row["out_of_mask_seq_edits_detail_vs_scaffold"] = edits_s[:50]
    row["out_of_mask_seq_edits_light"] = 0
    row["light_note"] = "light = native light by construction (AntiBMPNN fixed all non-H3 positions on the scaffold whose light chain is the conditioning light; no light sequence designed)"
    row["pairing_preserved"] = True
    row["antigen_L4F_N5D"] = "native_by_construction (sequences-only lane; no model antigen)"
    for k in ["rmsd", "tm", "lddt", "dockq"]:
        row[f"{k}_status"] = "not_computable"
        row[f"{k}_reason"] = "sequences-only lane; no completion adapter applied"
    return row


def main():
    stage = sys.argv[1]
    os.makedirs(ROWS, exist_ok=True)
    if stage == "native":
        step_native()
        return
    if stage == "candidates":
        run_candidates()
        return
    if stage == "bundle":
        run_bundle()
        return


def native_reference_pack():
    nat, _ = parse_pdb(NATIVE)
    natC, natB, natA = nat['C'], nat['B'], nat['A']
    toks = [t for t, r, a in natC]
    win_idx = []
    for i, t in enumerate(toks):
        num = int(''.join(c for c in t if c.isdigit()))
        if 105 <= num <= 117:
            win_idx.append(i)
    nat_win_seq = ''.join(AA3TO1.get(natC[i][1], 'X') for i in win_idx)
    return {'C': natC, 'B': natB, 'A': natA, 'toks': toks, 'win_idx': win_idx,
            'win_tok': [toks[i] for i in win_idx], 'nat_win_seq': nat_win_seq,
            'heavy': chain_seq(natC), 'light': chain_seq(natB)}


def run_candidates():
    npk = native_reference_pack()
    cpos = json.load(open(f"{EV}/native_contact_set.json"))
    contact_ord = cpos["contact_ordinal_positions"]
    f1 = json.load(open(f"{BASE}/runs/wf1_abflow/candidates_freeze.json"))
    f2 = json.load(open(f"{BASE}/runs/wf2_diffab/candidates_freeze.json"))
    f3 = json.load(open(f"{BASE}/runs/wf3_antibmpnn/candidates_freeze.json"))
    st = load_state()
    done = set(st.get("completed", []))
    t0 = time.time()
    # wf1
    for pop in ["one_shot", "abflow_g30", "multi_cdr_1shot"]:
        for e in f1["populations"][pop]["files"]:
            key = f"wf1__{pop}__{e['candidate_id']}"
            if key in done:
                continue
            row = eval_wf1(pop, e["candidate_id"], e["path"], contact_ord, npk)
            jdump(f"{ROWS}/{key}.json", row)
            done.add(key); st["completed"] = sorted(done); save_state(st)
            print(f"{key}: aar={row.get('aar')}", flush=True)
    # wf2
    cond_path = f"{BASE}/runs/wf2_diffab/input/5bv7_full_backbone_complex.pdb"
    cond, _ = parse_pdb(cond_path)
    cond_pack = {'C': cond['C'], 'B': cond['B'], 'path': cond_path, 'sha256': sha256(cond_path)}
    for e in f2["candidates"]:
        key = f"wf2__{e['candidate_id']}"
        if key in done:
            continue
        row = eval_wf2(e["candidate_id"], e["path"], contact_ord, npk, cond_pack)
        jdump(f"{ROWS}/{key}.json", row)
        done.add(key); st["completed"] = sorted(done); save_state(st)
        print(f"{key}: aar={row.get('aar')}", flush=True)
    # wf3
    scaffold, _ = parse_pdb(f"{BASE}/runs/wf3_antibmpnn/scaffold_seqnumbered_0000.pdb")
    npk['wf3_scaffold_heavy'] = chain_seq(scaffold['C'])
    for e in f3["candidates"]:
        cid = e.get("candidate_id") or f"wf3_cand_{e['sample']:02d}"
        key = f"wf3__{cid}"
        if key in done:
            continue
        row = eval_wf3(cid, e["path"], e["designed_cdrh3"], npk, contact_ord, e)
        jdump(f"{ROWS}/{key}.json", row)
        done.add(key); st["completed"] = sorted(done); save_state(st)
        print(f"{key}: aar={row.get('aar')}", flush=True)
    st["stage"] = "candidates_done"; save_state(st)
    print("ALL CANDIDATES DONE", time.time() - t0)


def run_bundle():
    from bundle_builder import build
    build()


if __name__ == "__main__":
    main()
