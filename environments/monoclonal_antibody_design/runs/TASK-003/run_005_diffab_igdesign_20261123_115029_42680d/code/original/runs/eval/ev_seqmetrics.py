#!/usr/bin/env python3
"""EV.seqmetrics: comparator sequence-distance metrics per candidate.
From ev_gateseq.csv CDR columns + ev_manifest.json sequences:
  - CDR-H3 / L3 Levenshtein edit distance to comparator_H965 and comparator_D12
    (Kabat CDR seqs from ev_gateseq.csv h3_seq/l3_seq; comparators' rows in same file)
  - CDR-H3 length difference to each comparator
  - FR identity %: per-candidate FR byte-identity already gated; here compute
    FR identity vs each comparator (FR = sequence with CDR-H3/L3 windows removed,
    using ANARCI Kabat indices; H and L separately, then combined)
  - near_duplicate flag: CDR-H3 edit distance < 3 to either comparator
Note: D12 uses IGKV1-39 light chain (C9) - noted in output.
Output: runs/EVAL/ev_seqmetrics.csv
"""
import csv, json, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")

pool = json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["eval_pool"]
manifest = {r["candidate_id"]: r for r in json.load(open(os.path.join(OUT, "ev_manifest.json")))["records"]}
anarci = json.load(open(os.path.join(OUT, "anarci", "anarci_results.json")))
gs = {}
with open(os.path.join(OUT, "ev_gateseq.csv")) as f:
    for row in csv.DictReader(f):
        gs[row["candidate_id"]] = row

def levenshtein(a, b):
    if a == b: return 0
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[-1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

def cdr_idx(cid, chain_key):
    rec = anarci[cid][chain_key]
    lo, hi = (95, 102) if chain_key == "vh" else (89, 97)
    out = []
    pos = 0
    for (num, ins), aa in rec["kabat_regions"]:
        if aa in ("-", None, ""): continue
        pos += 1
        if lo <= num <= hi:
            out.append(pos)
    return out

# sanity: reconstructed CDR from ANARCI indices must equal gateseq h3_seq/l3_seq
def check_cdr(cid, chain_key, expect):
    idx = cdr_idx(cid, chain_key)
    seq = manifest[cid][chain_key]
    got = "".join(seq[i - 1] for i in idx)
    assert got == expect, f"{cid} {chain_key}: ANARCI-window {got} != gateseq {expect}"

for comp in ("comparator_H965", "comparator_D12"):
    for ck, col in (("vh", "h3_seq"), ("vl", "l3_seq")):
        check_cdr(comp, ck, gs[comp][col])

rows = []
for cid in pool:
    if cid.startswith("comparator"):
        continue
    r = {"candidate_id": cid, "workflow": gs[cid]["workflow"]}
    h3, l3 = gs[cid]["h3_seq"], gs[cid]["l3_seq"]
    for comp, tag in (("comparator_H965", "h965"), ("comparator_D12", "d12")):
        h3c, l3c = gs[comp]["h3_seq"], gs[comp]["l3_seq"]
        r[f"h3_editdist_{tag}"] = levenshtein(h3, h3c)
        r[f"l3_editdist_{tag}"] = levenshtein(l3, l3c)
        r[f"h3_lendiff_{tag}"] = abs(len(h3) - len(h3c))
        # FR identity: remove CDR-H3/L3 windows, compare FR bytes
        vh, vl = manifest[cid]["vh"], manifest[cid]["vl"]
        vhc, vlc = manifest[comp]["vh"], manifest[comp]["vl"]
        ih3, il3 = cdr_idx(cid, "vh"), cdr_idx(cid, "vl")
        ih3c, il3c = cdr_idx(comp, "vh"), cdr_idx(comp, "vl")
        fr = "".join(c for i, c in enumerate(vh, 1) if i not in ih3) + \
             "".join(c for i, c in enumerate(vl, 1) if i not in il3)
        frc = "".join(c for i, c in enumerate(vhc, 1) if i not in ih3c) + \
              "".join(c for i, c in enumerate(vlc, 1) if i not in il3c)
        ident = sum(a == b for a, b in zip(fr, frc))
        r[f"fr_identity_pct_{tag}"] = round(100.0 * ident / max(len(fr), len(frc)), 2)
    r["h3_min_editdist"] = min(r["h3_editdist_h965"], r["h3_editdist_d12"])
    r["near_duplicate"] = "true" if r["h3_min_editdist"] < 3 else "false"
    r["d12_igkv1_39_note"] = "D12 VL is IGKV1-39 (not IGKV1-5); distances to D12 computed against its own VL"
    rows.append(r)

with open(os.path.join(OUT, "ev_seqmetrics.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
print(f"candidates={len(rows)}; ANARCI-vs-gateseq CDR window cross-check passed for both comparators")
nd = [r["candidate_id"] for r in rows if r["near_duplicate"] == "true"]
print(f"near_duplicates (<3 H3 edits to a comparator): {len(nd)}", nd[:10])
