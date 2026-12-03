#!/usr/bin/env python3
"""EV.prep: pool 3 design lanes + H965 + D12 into runs/EVAL/ev_manifest.json.

FASTA layouts differ by lane (verified on disk):
  W1: one header per candidate, VH line + VL line follow the header (21 headers / 42 seqs)
  W2/W3: separate <id>_VH and <id>_VL headers (58 = 29 pairs; 64 = 32 pairs)
Two-phase: records -> ev_manifest.partial.json -> ANARCI (kabat+chothia) -> final manifest.
Run with the diffab env python.
"""
import csv, hashlib, json, os, subprocess, sys

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison"
OUT = os.path.join(BASE, "runs", "EVAL")
PY = sys.executable  # diffab env python

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

def read_fasta(path):
    recs, name, buf = [], None, []
    for line in open(path):
        line = line.strip()
        if line.startswith(">"):
            if name is not None:
                recs.append((name, "".join(buf)))
            name, buf = line[1:], []
        elif line:
            buf.append(line)
    if name is not None:
        recs.append((name, "".join(buf)))
    return recs

def pairs_single_header(path):
    """W1 layout: header + 2 seq lines (VH, VL)."""
    recs, name, seqs = [], None, []
    for line in open(path):
        line = line.strip()
        if line.startswith(">"):
            if name is not None:
                recs.append((name, seqs))
            name, seqs = line[1:], []
        elif line:
            seqs.append(line)
    if name is not None:
        recs.append((name, seqs))
    out = []
    for h, ss in recs:
        assert len(ss) == 2, f"{h}: expected 2 seq lines, got {len(ss)}"
        out.append({"h_header": h, "vh": ss[0], "vl": ss[1]})
    return out

def pairs_paired_headers(path):
    """W2/W3 layout: <id>_VH then <id>_VL headers."""
    recs = read_fasta(path)
    out = []
    for i in range(0, len(recs) - 1, 2):
        (h1, s1), (h2, s2) = recs[i], recs[i + 1]
        assert h1.split()[0].endswith("_VH") and h2.split()[0].endswith("_VL"), f"bad pair {h1} / {h2}"
        out.append({"h_header": h1, "vh": s1, "l_header": h2, "vl": s2})
    return out

def parse_w2_ce():
    ce = {}
    p = os.path.join(BASE, "runs", "W2", "outputs", "w2_samples_raw.csv")
    for row in csv.DictReader(open(p)):
        ce[row["scope_seed"]] = {
            "ce_loss_h3": float(row["ce_loss_independent_hcdr3"]),
            "ce_loss_l3": float(row["ce_loss_independent_lcdr3"]),
        }
    return ce

def parse_w1_scores():
    sc = {}
    p = os.path.join(BASE, "runs", "W1_antibmpnn", "w1_candidates.fasta")
    for line in open(p):
        if line.startswith(">W1_cand_"):
            parts = line[1:].split()
            cid = parts[0]
            sc[cid] = {"sample": int(parts[1].split("=")[1]),
                       "score": float(parts[2].split("=")[1]),
                       "seq_recovery": float(parts[3].split("=")[1])}
    return sc

records = []

# --- W1: SKIPPED this campaign ---
# epitope_abgen job doc_id 6b00204e4eb6cc87f0e21d99 accepted 2026-11-20T10:26:19Z but
# result service returned "No Output Found" (safe_to_retry=false); no resubmission allowed.
# W1 contributes zero candidates; recorded in W1_epitope_abgen/status_outcome.json.
w1 = []
w1sc = {}
for p in w1:
    cid = p["h_header"].split()[0]
    records.append({
        "candidate_id": cid, "workflow": "W1_antibmpnn", "label": "candidate",
        "vh": p["vh"], "vl": p["vl"],
        "generator": {"tool": "AntiBMPNN antibmpnn_020 T=0.1 seed=37",
                      **w1sc.get(cid, {})},
    })

# --- W2 (all pooled; EV.gateseq applies liability gates) ---
w2 = pairs_paired_headers(os.path.join(BASE, "runs", "W2", "outputs", "w2_candidates.fasta"))
ce = parse_w2_ce()
for p in w2:
    base_id = p["h_header"].split()[0].replace("_VH", "")
    seed = p["h_header"].split("seed=")[1].split()[0]
    records.append({
        "candidate_id": base_id, "workflow": "W2_igdesign", "label": "candidate",
        "vh": p["vh"], "vl": p["vl"],
        "generator": {"tool": "IgDesign ESM-2 3B LMDesign fp16",
                      "seed": int(seed),
                      "cdr_h3_declared": p["h_header"].split("CDR-H3=")[1].split()[0],
                      "cdr_l3_declared": p["l_header"].split("CDR-L3=")[1].split()[0],
                      **ce.get(seed, {})},
    })

# --- W3 ---
w3 = pairs_paired_headers(os.path.join(BASE, "runs", "W3", "outputs", "w3_candidates.fasta"))
for p in w3:
    sid = p["h_header"].split()[0].replace("_VH", "").replace("w3_diffab_", "")
    records.append({
        "candidate_id": f"w3_diffab_{sid}", "workflow": "W3_diffab", "label": "candidate",
        "vh": p["vh"], "vl": p["vl"],
        "generator": {"tool": "DiffAb codesign_multicdrs.pt seed=20261123",
                      "sample_id": sid,
                      "cdr_h3_declared": p["h_header"].split("h3=")[1].split()[0],
                      "cdr_l3_declared": p["l_header"].split("l3=")[1].split()[0]},
    })

# --- comparators ---
derived = json.load(open(os.path.join(BASE, "research", "sources", "derived_sequences_and_analysis.json")))
records.append({
    "candidate_id": "comparator_H965", "workflow": "comparator", "label": "comparator_H965",
    "vh": derived["H965"]["VH"], "vl": derived["H965"]["VL"],
    "generator": {"tool": "n/a (published final design, Supplementary Table 7)",
                  "published_KD_nM": 81.6, "published_locator": "Nat Commun s41467-025-67361-9 Supplementary Table 7"},
})
records.append({
    "candidate_id": "comparator_D12", "workflow": "comparator", "label": "comparator_D12",
    "vh": derived["D12"]["VH"], "vl": derived["D12"]["VL"],
    "generator": {"tool": "n/a (PDB 8AS0 SEQRES; Peissert 2022 AMG library)",
                  "vl_germline_note": "IGKV1-39*01 (not IGKV1-5) - D12 VL distances noted with this caveat"},
})

assert len({r["candidate_id"] for r in records}) == len(records), "duplicate candidate_id"

# --- phase 1: partial manifest for the ANARCI helper ---
json.dump({"records": records}, open(os.path.join(OUT, "ev_manifest.partial.json"), "w"))

# --- phase 2: ANARCI Kabat + Chothia ---
anarci_script = os.path.join(OUT, "anarci", "anarci_calls.py")
results_json = os.path.join(OUT, "anarci", "anarci_results.json")
subprocess.run([PY, anarci_script, results_json], check=True)
anarci_res = json.load(open(results_json))

KABAT_CDR = {"H": {"H1": (31, 35), "H2": (50, 65), "H3": (95, 102)},
             "K": {"L1": (24, 34), "L2": (50, 56), "L3": (89, 97)},
             "L": {"L1": (24, 34), "L2": (50, 56), "L3": (89, 97)}}
CHOTHIA_CDR = {"H": {"H1": (26, 32), "H2": (52, 56), "H3": (95, 102)},
               "K": {"L1": (24, 34), "L2": (50, 56), "L3": (95, 102)},
               "L": {"L1": (24, 34), "L2": (50, 56), "L3": (95, 102)}}

def extract(regions, ranges):
    out = {}
    for name, (lo, hi) in ranges.items():
        aa = [a for (num, ins), a in regions if lo <= num <= hi]
        out[name] = "".join(aa)
    return out

for rec in records:
    an = anarci_res[rec["candidate_id"]]
    rec["cdr_calls"] = {}
    for chain in ("vh", "vl"):
        ct = an[chain]["chain_type"]
        rec["cdr_calls"][chain] = {
            "chain_type": ct,
            "schemes": ["kabat", "chothia"],
            "kabat": extract(an[chain]["kabat_regions"], KABAT_CDR[ct]),
            "chothia": extract(an[chain]["chothia_regions"], CHOTHIA_CDR[ct]),
            "kabat_identity_pct": an[chain]["kabat_identity_pct"],
        }
    rec["notes"] = []

manifest = {
    "node": "EV.prep",
    "n_records": len(records),
    "counts": {"W1": sum(1 for r in records if r["workflow"] == "W1_antibmpnn"),
               "W2": sum(1 for r in records if r["workflow"] == "W2_igdesign"),
               "W3": sum(1 for r in records if r["workflow"] == "W3_diffab"),
               "comparators": 2},
    "anarci": {"env": "diffab", "schemes": ["kabat", "chothia"], "n_chains": 2 * len(records)},
    "inputs_sha256": {
        "w1_fasta": "SKIPPED (epitope_abgen result-service blocker doc_id 6b00204e4eb6cc87f0e21d99)",
        "w2_fasta": sha256(os.path.join(BASE, "runs", "W2", "outputs", "w2_candidates.fasta")),
        "w3_fasta": sha256(os.path.join(BASE, "runs", "W3", "outputs", "w3_candidates.fasta")),
        "derived_sequences": sha256(os.path.join(BASE, "research", "sources", "derived_sequences_and_analysis.json")),
    },
    "records": records,
}
json.dump(manifest, open(os.path.join(OUT, "ev_manifest.json"), "w"), indent=1)
print(f"EV.prep complete: {manifest['n_records']} records "
      f"(W1={manifest['counts']['W1']}, W2={manifest['counts']['W2']}, W3={manifest['counts']['W3']}, comparators=2)")
