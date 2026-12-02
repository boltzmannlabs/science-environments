"""S2: candidate verification (SP-3) + dedupe (SP-4) + selection of the evaluation batch.

Hard asserts per frozen plan (pairing_mask_integrity endpoint):
  - VH exactly 120 aa, VL exactly 107 aa
  - framework byte-identical to the reference (everything outside mask (a))
  - zero new Cys anywhere in VH/VL; H22/H96/L23/L88 unchanged
  - all edits inside the declared mask (a) windows
  - no candidate identical to the reference; no CDR equals reference in ALL six windows
  - paired VH/VL unique (sha256 dedupe)
Selection (frozen BEFORE any evaluation score exists; uses only igdesign's own CE losses):
  - rank by mean of 6 independent CE losses ascending (design-tool likelihood)
  - diversity constraint: at most 2 candidates sharing the same HCDR3, at most 3 sharing the same LCDR3
  - top 8 unique eligible candidates -> T001-D-001..008 (namespace avoids run_001 T001-C### and prior T001-A/B-###)
The unmodified reference is carried as record REFERENCE (not a candidate).
"""
import hashlib, json, sys
import pandas as pd
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
mask = json.load(open(RUN / "inputs/mask_declaration.json"))
REF_VH = mask["reference_sequences"]["VH_120"]
REF_VL = mask["reference_sequences"]["VL_107"]
WINDOWS = {  # CDR name -> (chain, deposited 1-based inclusive range)
    "hcdr1": ("VH", 26, 33), "hcdr2": ("VH", 51, 58), "hcdr3": ("VH", 97, 109),
    "lcdr1": ("VL", 27, 32), "lcdr2": ("VL", 50, 52), "lcdr3": ("VL", 89, 97),
}
for name, (ch, a, b) in WINDOWS.items():
    ref = REF_VH if ch == "VH" else REF_VL
    assert (b - a + 1) == len(ref[a - 1:b]), name

df = pd.read_csv(RUN / "raw/igdesign_platform_output.csv")
CE = [c for c in df.columns if c.startswith("ce_loss")]
assert len(CE) == 6

def build(vh_cdrs, vl_cdrs):
    vh, vl = list(REF_VH), list(REF_VL)
    for name, seq in vh_cdrs.items():
        ch, a, b = WINDOWS[name]; assert len(seq) == b - a + 1, (name, seq)
        vh[a - 1:b] = list(seq)
    for name, seq in vl_cdrs.items():
        ch, a, b = WINDOWS[name]; assert len(seq) == b - a + 1, (name, seq)
        vl[a - 1:b] = list(seq)
    return "".join(vh), "".join(vl)

editable = set()
for ch, a, b in WINDOWS.values():
    ref = REF_VH if ch == "VH" else REF_VL
    editable |= {(ch, p) for p in range(a, b + 1)}
protected_cys = {"VH": [22, 96], "VL": [23, 88]}

def verify(vh, vl):
    fails = []
    if len(vh) != 120: fails.append(f"VH_len_{len(vh)}")
    if len(vl) != 107: fails.append(f"VL_len_{len(vl)}")
    if fails: return fails
    for label, seq, ref, ch in (("VH", vh, REF_VH, "VH"), ("VL", vl, REF_VL, "VL")):
        for i, (a, b) in enumerate(zip(seq, ref), start=1):
            if a != b and (ch, i) not in editable:
                fails.append(f"{label}_edit_outside_mask_{i}")
        for p in protected_cys[ch]:
            if seq[p - 1] != "C": fails.append(f"{label}_disulfide_cys_changed_{p}")
        for i, a in enumerate(seq, start=1):
            if a == "C" and ref[i - 1] != "C": fails.append(f"{label}_new_cys_{i}")
    return fails

rows, rej = [], []
seen = {}
for idx, r in df.iterrows():
    vh_c = {k: str(r[k]) for k in ("hcdr1", "hcdr2", "hcdr3")}
    vl_c = {k: str(r[k]) for k in ("lcdr1", "lcdr2", "lcdr3")}
    vh, vl = build(vh_c, vl_c)
    cid = f"row_{idx:04d}"
    fails = verify(vh, vl)
    if fails:
        rej.append({"source_row": int(idx), "reason": "verify_fail", "details": fails}); continue
    if vh == REF_VH and vl == REF_VL:
        rej.append({"source_row": int(idx), "reason": "identical_to_reference"}); continue
    key = hashlib.sha256((vh + "|" + vl).encode()).hexdigest()
    if key in seen:
        rej.append({"source_row": int(idx), "reason": "duplicate_pair", "dup_of": seen[key]}); continue
    seen[key] = cid
    muts = []
    for label, seq, ref, ch in (("H", vh, REF_VH, "VH"), ("L", vl, REF_VL, "VL")):
        for i, (a, b) in enumerate(zip(seq, ref), start=1):
            if a != b: muts.append(f"{label}{i}{b}{a}")
    rows.append({"source_row": int(idx), "pair_sha256": key, "VH": vh, "VL": vl,
                 "hcdr3": vh_c["hcdr3"], "lcdr3": vl_c["lcdr3"],
                 "cdrs": {**vh_c, **vl_c}, "n_mutations": len(muts), "mutations_deposited_namespace": muts,
                 "mean_ce_loss": float(r[CE].mean()), "ce_losses": {c: float(r[c]) for c in CE}})
elig = pd.DataFrame(rows)
elig = elig.sort_values("mean_ce_loss", kind="mergesort").reset_index(drop=True)

# diversity-aware frozen selection
sel, h3_count, l3_count = [], {}, {}
for _, r in elig.iterrows():
    if len(sel) >= 8: break
    if h3_count.get(r.hcdr3, 0) >= 2 or l3_count.get(r.lcdr3, 0) >= 3: continue
    sel.append(r); h3_count[r.hcdr3] = h3_count.get(r.hcdr3, 0) + 1; l3_count[r.lcdr3] = l3_count.get(r.lcdr3, 0) + 1
if len(sel) < 8:  # fill ignoring diversity caps
    chosen = {int(s.source_row) for s in sel}
    for _, r in elig.iterrows():
        if len(sel) >= 8: break
        if int(r.source_row) in chosen: continue
        sel.append(r)

cands = []
for k, r in enumerate(sel, start=1):
    cands.append({"candidate_id": f"T001-D-{k:03d}", "source_row": int(r.source_row), "pair_sha256": r.pair_sha256,
                  "VH": r.VH, "VL": r.VL, "cdrs": r.cdrs, "n_mutations": int(r.n_mutations),
                  "mutations_deposited_namespace": r.mutations_deposited_namespace, "mean_ce_loss": float(r.mean_ce_loss),
                  "ce_losses": r.ce_losses})
reference = {"candidate_id": "REFERENCE", "VH": REF_VH, "VL": REF_VL,
             "pair_sha256": hashlib.sha256((REF_VH + "|" + REF_VL).encode()).hexdigest(),
             "n_mutations": 0, "mutations_deposited_namespace": [], "role": "unmodified_trastuzumab_reference"}
out = {"namespace": mask["namespace"], "generator": "igdesign platform doc 6b00316e0d6c3e1e11b891fc (reused; 1000 samples)",
       "selection_rule": "eligibles ranked by mean 6-CDR independent CE loss ascending; diversity caps (<=2 per HCDR3, <=3 per LCDR3); top 8; selection never uses evaluation scores (frozen pre-evaluation in plan D4/D7)",
       "counts": {"samples": int(len(df)), "eligible_unique": int(len(elig)), "rejected": len(rej), "selected": len(cands)},
       "reference": reference, "candidates": cands,
       "rejections_summary": pd.Series([x["reason"] for x in rej]).value_counts().to_dict()}
json.dump(out, open(RUN / "inputs/candidates_verified.json", "w"), indent=2)
json.dump({"rejections": rej}, open(RUN / "inputs/qc_rejections.json", "w"), indent=2)
print(json.dumps(out["counts"]))
for c in cands: print(c["candidate_id"], "muts", c["n_mutations"], "ce", round(c["mean_ce_loss"], 3), "H3", c["cdrs"]["hcdr3"], "L3", c["cdrs"]["lcdr3"])
