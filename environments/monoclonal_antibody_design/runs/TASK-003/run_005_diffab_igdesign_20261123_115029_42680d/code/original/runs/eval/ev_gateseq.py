#!/usr/bin/env python3
"""EV.gateseq: cheap sequence gates on the pooled manifest (before any GPU).

Gates (plan section 7, frozen):
  a) FR byte-identity to Table 1, all 8 segments (sequential Chothia-segment
     arithmetic, plan section 1: VH 1-25/33-51/58-98/FR-H4(11); VL 1-23/35-49/
     57-88/FR-L4(10); CDR-H3 = 99..98+Lh, CDR-L3 = 89..88+Ll)
  b) CDR length windows: H3 7-18, L3 9-11; H1 7, H2 6, L1 11, L2 7 (Chothia)
  c) pairing intact (both chains present, arithmetic consistent)
  d) liability scan on all 6 Chothia CDRs:
     - new Cys (gate-fail; germline/placeholders carry none)
     - N-glyc motif N[^P][ST] (gate-fail)
     - NG/NS deamidation (flag), Met oxidation (flag), consecutive-liability run (flag)
Comparators bypass gates; liabilities still reported.

Cap: 48 Protenix records total = 46 candidates + 2 comparators. If passers > 46,
lane-balanced proportional allocation (assignment: lane balance before ranking);
within lane: W2 by CE loss (h3+l3 sum, lower first), W3 by design-pose
antibody-PD1 CA<10A contact count (higher first) then candidate_id, W1 by
candidate_id (all W1 share the stage0 pose - identical contact counts).
Outputs: ev_gateseq.csv, ev_eval_pool.json.
Run with protenix_fresh python (needs no external deps beyond stdlib here).
"""
import csv, glob, json, math, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")

derived = json.load(open(os.path.join(BASE, "research", "sources", "derived_sequences_and_analysis.json")))
T1 = derived["framework_table1"]
GERM_CDR = {"H1": "GFTFSSY", "H2": "SGSGGS", "L1": "RASQSISSWLA", "L2": "DASSLES"}

m = json.load(open(os.path.join(OUT, "ev_manifest.json")))
records = m["records"]

def segments(vh, vl):
    """Sequential Chothia-segment split. Returns dict or raises on inconsistency."""
    if len(vh) < 109:
        raise ValueError("VH too short")
    lh = len(vh) - 109
    if len(vl) < 98:
        raise ValueError("VL too short")
    ll = len(vl) - 98
    seg = {
        "FR-H1": vh[0:25], "H1": vh[25:32], "FR-H2": vh[32:51], "H2": vh[51:57],
        "FR-H3": vh[57:98], "H3": vh[98:98 + lh], "FR-H4": vh[98 + lh:],
        "FR-L1": vl[0:23], "L1": vl[23:34], "FR-L2": vl[34:49], "L2": vl[49:56],
        "FR-L3": vl[56:88], "L3": vl[88:88 + ll], "FR-L4": vl[88 + ll:],
        "lh": lh, "ll": ll,
    }
    return seg

def liabilities(cdr_dict):
    """Liability scan over the 6 Chothia CDRs. Returns (n_cys, n_glyc, flags_list, count)."""
    flags = []
    n_cys = n_glyc = 0
    for name, seq in cdr_dict.items():
        for i, a in enumerate(seq):
            if a == "C":
                n_cys += 1
                flags.append(f"new_Cys:{name}:{i+1}")
        for i in range(len(seq) - 2):
            tri = seq[i:i + 3]
            if tri[0] == "N" and tri[1] != "P" and tri[2] in "ST":
                n_glyc += 1
                flags.append(f"n_glyc:{name}:{tri}:{i+1}")
            if tri[0:2] in ("NG", "NS"):
                flags.append(f"deamidation:{name}:{tri[0:2]}:{i+1}")
        for i, a in enumerate(seq):
            if a == "M":
                flags.append(f"met_oxidation:{name}:{i+1}")
    # consecutive-liability run: >=2 adjacent positions each carrying any flagged residue
    for name, seq in cdr_dict.items():
        run = 0
        for i in range(len(seq) - 1):
            pair_flagged = False
            for j in (i, i + 1):
                ctx = seq[max(0, j - 2):j + 3]
                a = seq[j]
                is_liab = (a == "C" or a == "M" or
                           (a == "N" and any(
                               seq[k] != "P" and seq[k + 1] in "ST"
                               for k in range(max(0, j - 2), min(len(seq) - 2, j) + 1))) or
                           (a in "GS" and j > 0 and seq[j - 1] == "N" and seq[j - 2:j] == "N"))
                # simpler: mark N that starts NG/NS/N[^P][ST]
                if a == "N" and j + 2 < len(seq) and seq[j + 1] != "P" and seq[j + 2] in "ST":
                    is_liab = True
                if a == "N" and j + 1 < len(seq) and seq[j + 1] in "GS":
                    is_liab = True
                if j == i:
                    run = (run + 1) if is_liab else 0
                else:
                    if is_liab and run >= 1:
                        pair_flagged = True
            if pair_flagged and run >= 1:
                flags.append(f"consecutive_liability:{name}:{i+1}")
    return n_cys, n_glyc, sorted(set(flags)), len(sorted(set(flags)))

# ---- W3 design-pose contact counts (for cap prioritization) ----
def ca_contacts_pdb(path, cutoff=10.0):
    """Count antibody-antigen CA pairs < cutoff A. Chains auto-detected by seq."""
    three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
             'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
             'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
    chains = {}
    for line in open(path):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            ch = line[21]
            resn = line[17:20].strip()
            if resn not in three:
                continue
            x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            chains.setdefault(ch, {"seq": [], "ca": []})
            chains[ch]["seq"].append(three[resn])
            chains[ch]["ca"].append((x, y, z))
    return {c: {"".join(v["seq"]): v["ca"]} for c, v in chains.items()}

w3_collect = json.load(open(os.path.join(BASE, "runs", "W3", "outputs", "w3_collect.json")))
w3_contacts = {}
PD1 = "LDSPDRPWNPPTFSPALLVVTEGDNATFTCSFSNTSESFVLNWYRMSPSNQTDKLAAFPEDRSQPGQDCRFRVTQLPNGRDFHMSVVRARRNDSGTYLCGAISLAPKAQIKESLRAELRVTERRAE"
for cand in w3_collect["candidates"]:
    pdb = cand["pdb"]
    if not os.path.exists(pdb):
        continue
    ch = ca_contacts_pdb(pdb)
    ag = ab_h = ab_l = None
    for cname, d in ch.items():
        (seq,) = d.keys()
        if seq == PD1:
            ag = list(d.values())[0]
        elif len(seq) == len(cand["vh"]) and seq == cand["vh"]:
            ab_h = list(d.values())[0]
        elif len(seq) + 1 == len(cand["vh"]) and seq == cand["vh"][:-1]:
            ab_h = list(d.values())[0] + [None]  # cropped terminal; CA may miss
        elif seq == cand["vl"] or seq == cand["vl"][:-1]:
            ab_l = list(d.values())[0]
    if ag is None or ab_h is None or ab_l is None:
        w3_contacts[cand["sample_id"]] = None
        continue
    n = 0
    cutoff = 10.0
    for pa in [p for p in ab_h + ab_l if p]:
        for pg in ag:
            if (pa[0] - pg[0]) ** 2 + (pa[1] - pg[1]) ** 2 + (pa[2] - pg[2]) ** 2 < cutoff * cutoff:
                n += 1
    w3_contacts[cand["sample_id"]] = n

# ---- gates ----
rows = []
for rec in records:
    cid = rec["candidate_id"]
    is_comp = rec["label"].startswith("comparator")
    fails = []
    try:
        seg = segments(rec["vh"], rec["vl"])
    except ValueError as e:
        seg = None
        fails.append(f"segment_arithmetic:{e}")
    if seg:
        for fr in ("FR-H1", "FR-H2", "FR-H3", "FR-H4", "FR-L1", "FR-L2", "FR-L3", "FR-L4"):
            if seg[fr] != T1[fr]:
                fails.append(f"fr_mismatch:{fr}")
        if not (7 <= seg["lh"] <= 18):
            fails.append(f"h3_len:{seg['lh']}")
        if not (9 <= seg["ll"] <= 11):
            fails.append(f"l3_len:{seg['ll']}")
        for c, exp in (("H1", 7), ("H2", 6), ("L1", 11), ("L2", 7)):
            if len(seg[c]) != exp:
                fails.append(f"cdr_len:{c}:{len(seg[c])}")
        cdr6 = {k: seg[k] for k in ("H1", "H2", "H3", "L1", "L2", "L3")}
        n_cys, n_glyc, flags, n_liab = liabilities(cdr6)
    else:
        cdr6 = {}
        n_cys = n_glyc = n_liab = 0
        flags = ["segment_arithmetic_failed"]
    if not is_comp:
        if n_cys:
            fails.append(f"new_cys:{n_cys}")
        if n_glyc:
            fails.append(f"n_glyc_motif:{n_glyc}")
    # cross-check ANARCI chothia H3/L3 vs segment arithmetic
    an_h3 = rec["cdr_calls"]["vh"]["chothia"]["H3"] if seg else ""
    an_l3 = rec["cdr_calls"]["vl"]["chothia"]["L3"] if seg else ""
    anarci_match = bool(seg) and an_h3 == seg["H3"] and an_l3 == seg["L3"]
    rows.append({
        "candidate_id": cid, "workflow": rec["workflow"], "label": rec["label"],
        "vh_len": len(rec["vh"]), "vl_len": len(rec["vl"]),
        "h3_len": seg["lh"] if seg else -1, "l3_len": seg["ll"] if seg else -1,
        "h3_seq": seg["H3"] if seg else "", "l3_seq": seg["L3"] if seg else "",
        "fr_identity_pass": not any(f.startswith("fr_mismatch") for f in fails),
        "length_windows_pass": not any(f.startswith(("h3_len", "l3_len", "cdr_len")) for f in fails),
        "n_new_cys": n_cys, "n_n_glyc": n_glyc, "n_liability_flags": n_liab,
        "liability_flags": ";".join(flags),
        "anarci_chothia_h3": an_h3, "anarci_chothia_l3": an_l3,
        "anarci_match_arithmetic": anarci_match,
        "gates_pass": (not fails) if not is_comp else None,
        "gates_bypassed_comparator": is_comp,
        "fail_reasons": ";".join(fails),
    })

# ---- cap: lane-balanced 46 candidate slots ----
passers = [r for r in rows if r["gates_pass"]]
comps = [r for r in rows if r["gates_bypassed_comparator"]]
CAP = 46
by_lane = {"W1_antibmpnn": [], "W2_igdesign": [], "W3_diffab": []}
for r in passers:
    by_lane[r["workflow"]].append(r)

gen = {r["candidate_id"]: r for r in records}
def w2_key(r):
    g = gen[r["candidate_id"]]["generator"]
    return (g.get("ce_loss_h3", 99) + g.get("ce_loss_l3", 99), r["candidate_id"])
def w3_key(r):
    sid = gen[r["candidate_id"]]["generator"]["sample_id"]
    c = w3_contacts.get(sid)
    return (-(c if c is not None else -1), r["candidate_id"])
def w1_key(r):
    return (r["candidate_id"],)

if len(passers) > CAP:
    total = len(passers)
    quota = {}
    raw = {}
    for lane, lst in by_lane.items():
        raw[lane] = CAP * len(lst) / total
        quota[lane] = math.floor(raw[lane])
    rem = CAP - sum(quota.values())
    for lane in sorted(raw, key=lambda l: raw[l] - quota[l], reverse=True):
        if rem <= 0:
            break
        quota[lane] += 1
        rem -= 1
    keys = {"W1_antibmpnn": w1_key, "W2_igdesign": w2_key, "W3_diffab": w3_key}
    selected = []
    for lane, lst in by_lane.items():
        lst_sorted = sorted(lst, key=keys[lane])
        selected.extend(lst_sorted[:quota[lane]])
        for r in lst_sorted[quota[lane]:]:
            r["fail_reasons"] = (r["fail_reasons"] + ";" if r["fail_reasons"] else "") + "cap_dropped"
    sel_ids = {r["candidate_id"] for r in selected}
else:
    quota = {lane: len(lst) for lane, lst in by_lane.items()}
    sel_ids = {r["candidate_id"] for r in passers}

pool_ids = sorted(sel_ids) + [c["candidate_id"] for c in comps]

# ---- outputs ----
with open(os.path.join(OUT, "ev_gateseq.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

json.dump({
    "node": "EV.gateseq",
    "n_total": len(rows),
    "n_pass": len(passers),
    "n_fail": len(rows) - len(passers) - len(comps),
    "failed_ids": {r["candidate_id"]: r["fail_reasons"] for r in rows
                   if r["gates_pass"] is False},
    "cap": {"total_records": 48, "candidate_slots": CAP, "applicable": len(passers) > CAP,
            "lane_quota": quota,
            "priority": {"W2": "CE loss (h3+l3) ascending", "W3": "design-pose CA<10A contact count descending then id",
                         "W1": "candidate_id (all W1 share stage0 pose: contact counts identical)"},
            "w3_design_pose_contacts": w3_contacts},
    "eval_pool": pool_ids,
    "comparators_in_pool": [c["candidate_id"] for c in comps],
}, open(os.path.join(OUT, "ev_eval_pool.json"), "w"), indent=1)

print(f"gateseq: {len(passers)}/{len(rows) - len(comps)} candidates pass, "
      f"{len(rows) - len(passers) - len(comps)} fail; pool={len(pool_ids)} records "
      f"(quota {quota}); comparators={len(comps)}")
for r in rows:
    if r["gates_pass"] is False:
        print("  FAIL", r["candidate_id"], r["fail_reasons"])
