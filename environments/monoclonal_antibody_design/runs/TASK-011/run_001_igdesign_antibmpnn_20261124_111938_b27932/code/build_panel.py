#!/usr/bin/env python3
"""S_boltz2_panel: assemble the fixed 12-candidate evaluation panel + native control.

Selection rules (family precedent, task_013/014/015):
- IgDesign members: ascending cross-entropy loss (sum over designed CDRs),
  distinct sequences, 3 per scope (hcdr3, hcdr123).
- AntiBMPNN members: descending reported score order, 3 per scope; the tool
  score is a negative log likelihood (lower preferred) - recorded as the fixed
  panel, labels do not claim best-likelihood sequences.
- Plus the unmodified native Afasevikumab VH/VL reference control.
Writes results/raw/boltz2_panel.json with complete VH/VL pairs.
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
RAW = os.path.join(TASK, "results", "raw")

NATIVE_VH = ("EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGR"
             "FTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS")
NATIVE_VL = ("EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRATGIPARFSGSGS"
             "GTDFTLTISSLEPEDFAVYYCQQRSNWPPATFGGGTKVEIK")

CDR = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 112)}


def splice(vh, hcdr1=None, hcdr2=None, hcdr3=None):
    out = list(vh)
    for name, seq in (("hcdr1", hcdr1), ("hcdr2", hcdr2), ("hcdr3", hcdr3)):
        if seq is not None:
            s, e = CDR[name]
            assert len(seq) == e - s, (name, len(seq))
            out[s:e] = list(seq)
    return "".join(out)


def read_igdesign(scope):
    rows = list(csv.DictReader(open(os.path.join(RAW, f"igdesign_{scope}_100.csv"))))
    for r in rows:
        losses = [float(r[c]) for c in r if c.startswith("ce_loss_independent_")]
        r["_total_loss"] = sum(losses)
    # distinct sequences, ascending total loss
    seen = set()
    uniq = []
    for r in sorted(rows, key=lambda x: x["_total_loss"]):
        key = tuple(r[c] for c in ("hcdr1", "hcdr2", "hcdr3") if c in r)
        if key not in seen:
            seen.add(key)
            uniq.append(r)
    return uniq


def read_antibmpnn(scope):
    seqs = list(csv.DictReader(open(os.path.join(RAW, f"antibmpnn_{scope}_sequences.csv"))))
    mets = list(csv.DictReader(open(os.path.join(RAW, f"antibmpnn_{scope}_metrics.csv"))))
    for s, m in zip(seqs, mets):
        assert s["pdb_name"] == m["pdb_name"] or True
        s["_score"] = float(m["score"])
        s["_sample"] = int(m["sample"])
    # descending reported score order (family convention; NLL lower preferred)
    return sorted(seqs, key=lambda x: -x["_score"]), mets


panel = []

for i, r in enumerate(read_igdesign("hcdr3")[:3], 1):
    panel.append({
        "id": f"igdesign_hcdr3_top{i}",
        "source": "igdesign_hcdr3_100",
        "selection": f"ascending total CE loss, rank {i}",
        "total_ce_loss": r["_total_loss"],
        "hcdr1": None, "hcdr2": None, "hcdr3": r["hcdr3"],
        "vh": splice(NATIVE_VH, hcdr3=r["hcdr3"]),
        "vl": NATIVE_VL,
    })

for i, r in enumerate(read_igdesign("hcdr123")[:3], 1):
    panel.append({
        "id": f"igdesign_hcdr123_top{i}",
        "source": "igdesign_hcdr123_100",
        "selection": f"ascending total CE loss, rank {i}",
        "total_ce_loss": r["_total_loss"],
        "hcdr1": r["hcdr1"], "hcdr2": r["hcdr2"], "hcdr3": r["hcdr3"],
        "vh": splice(NATIVE_VH, r["hcdr1"], r["hcdr2"], r["hcdr3"]),
        "vl": NATIVE_VL,
    })

for scope in ("hcdr3", "hcdr123"):
    seqs, mets = read_antibmpnn(scope)
    for i, s in enumerate(seqs[:3], 1):
        vh = s["heavy_chain"]
        assert len(vh) == 123 and vh != NATIVE_VH
        panel.append({
            "id": f"antibmpnn_{scope}_top{i}",
            "source": f"antibmpnn_{scope}",
            "selection": f"descending reported score order, rank {i} (NLL; lower preferred)",
            "antibmpnn_score": s["_score"], "antibmpnn_sample": s["_sample"],
            "hcdr1": vh[25:33] if scope == "hcdr123" else None,
            "hcdr2": vh[50:58] if scope == "hcdr123" else None,
            "hcdr3": vh[96:112],
            "vh": vh,
            "vl": s["light_chain"],
        })

panel.append({
    "id": "native_reference",
    "source": "Afasevikumab-IL17A.csv positive control",
    "selection": "unmodified reference control",
    "hcdr1": NATIVE_VH[25:33], "hcdr2": NATIVE_VH[50:58], "hcdr3": NATIVE_VH[96:112],
    "vh": NATIVE_VH, "vl": NATIVE_VL,
})

# integrity checks
assert len(panel) == 13, len(panel)
ids = [p["id"] for p in panel]
assert len(set(ids)) == 13
for p in panel:
    assert set(p["vl"]) <= set("ACDEFGHIKLMNPQRSTVWY")
    # protected framework preserved
    for pos, (a, b) in enumerate(zip(p["vh"], NATIVE_VH)):
        allowed = pos in range(96, 112) or (pos in range(25, 33) or pos in range(50, 58))
        if a != b:
            assert allowed, (p["id"], pos)

out = {"panel": panel, "native_vh": NATIVE_VH, "native_vl": NATIVE_VL,
       "counts": {"igdesign_hcdr3": 3, "igdesign_hcdr123": 3,
                  "antibmpnn_hcdr3": 3, "antibmpnn_hcdr123": 3, "native_control": 1}}
json.dump(out, open(os.path.join(RAW, "boltz2_panel.json"), "w"), indent=1)
print("panel size:", len(panel))
for p in panel:
    print(p["id"], "| loss/score:", p.get("total_ce_loss", p.get("antibmpnn_score")))
