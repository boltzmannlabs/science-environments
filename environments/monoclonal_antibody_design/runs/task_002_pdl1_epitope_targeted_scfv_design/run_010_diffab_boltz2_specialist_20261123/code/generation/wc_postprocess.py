#!/usr/bin/env python3
"""W-C postprocess: verify, filter, dedup AntiBMPNN split-chain output; emit candidate artifacts.

Checks per sequence: (i) all fixed positions byte-identical to parent framework (per-chain);
(ii) VH=120, VL=107; (iii) CDR segment lengths 8/8/13/6/6/9 by construction.
Emits: intact scFv FASTA (VH-linker-VL, linker AGGGGSGGGGSGGGS), candidates JSON with CDRs, dedup stats.
"""
import json, os, re, hashlib
from datetime import datetime, timezone

GEN = "/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_002_pdl1_epitope_targeted_scfv_design/generation"
RAW = os.path.join(GEN, "wc_antibmpnn_out", "seqs")
LINKER = "AGGGGSGGGGSGGGS"
MASK = json.load(open(os.path.join(GEN, "wc_mask_definition.json")))
VH_ED = {p for v in MASK["vh_editable"].values() for p in v}
VL_ED = {p for v in MASK["vl_editable"].values() for p in v}

PARENT_VH = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWYGYGFYAMDYWGQGTLVTVSS"
PARENT_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSVSSAVAWYQQKPGKAPKLLIYSASSLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQYYSTPPTFGQGTKVEIK"
assert len(PARENT_VH) == 120 and len(PARENT_VL) == 107

fa = open([os.path.join(RAW, f) for f in os.listdir(RAW) if f.endswith(".fa")][0]).read().splitlines()
recs = []
meta = None
for line in fa:
    if line.startswith(">T="):
        m = re.search(r"sample=(\d+), score=([\d.-]+), global_score=([\d.-]+), seq_recovery=([\d.]+)", line)
        meta = {"sample": int(m.group(1)), "score": float(m.group(2)), "global_score": float(m.group(3)), "seq_recovery": float(m.group(4))}
    elif line.startswith(">"):
        meta = {"sample": 0, "native": True}
    elif line.strip() and meta is not None:
        vh, vl = line.strip().split("/")
        recs.append((meta, vh, vl))

cands, violators = [], 0
for meta, vh, vl in recs:
    if meta.get("native"):
        continue
    ok = len(vh) == 120 and len(vl) == 107
    if ok:
        for i in range(120):
            if (i + 1) not in VH_ED and vh[i] != PARENT_VH[i]:
                ok = False; break
    if ok:
        for i in range(107):
            if (i + 1) not in VL_ED and vl[i] != PARENT_VL[i]:
                ok = False; break
    if not ok:
        violators += 1
        continue
    cdrs = {
        "CDRH1": "".join(vh[p - 1] for p in MASK["vh_editable"]["CDRH1"]),
        "CDRH2": "".join(vh[p - 1] for p in MASK["vh_editable"]["CDRH2"]),
        "CDRH3": "".join(vh[p - 1] for p in MASK["vh_editable"]["CDRH3"]),
        "CDRL1": "".join(vl[p - 1] for p in MASK["vl_editable"]["CDRL1"]),
        "CDRL2": "".join(vl[p - 1] for p in MASK["vl_editable"]["CDRL2"]),
        "CDRL3": "".join(vl[p - 1] for p in MASK["vl_editable"]["CDRL3"]),
    }
    assert [len(cdrs[k]) for k in ["CDRH1","CDRH2","CDRH3","CDRL1","CDRL2","CDRL3"]] == [8,8,13,6,6,9]
    scfv = vh + LINKER + vl
    assert len(scfv) == 242
    cands.append({"sample": meta["sample"], "score": meta["score"], "global_score": meta["global_score"],
                  "seq_recovery": meta["seq_recovery"], "cdrs": cdrs, "vh": vh, "vl": vl, "scfv": scfv})

seen, uniq = set(), []
for c in sorted(cands, key=lambda x: -x["score"]):
    if c["scfv"] not in seen:
        seen.add(c["scfv"]); uniq.append(c)
for i, c in enumerate(uniq):
    c["candidate_id"] = f"wc_{i:03d}"

with open(os.path.join(GEN, "wc_candidates.fasta"), "w") as f:
    for c in uniq:
        f.write(f">{c['candidate_id']} parent=wc_parent_HL antibmpnn_020 seed42 T0.25 mpnn_score={c['score']:.4f} VH(1-120)|linker(121-135)|VL(136-242)\n{c['scfv']}\n")
    f.write(f">parent_control VH(1-120)|linker(121-135)|VL(136-242)\n{PARENT_VH + LINKER + PARENT_VL}\n")
json.dump({"generated_utc": datetime.now(timezone.utc).isoformat(), "raw": len(recs) - 1, "passing": len(cands),
           "violators": violators, "unique": len(uniq), "candidates": uniq},
          open(os.path.join(GEN, "wc_candidates.json"), "w"), indent=1)
print(f"OK: raw={len(recs)-1} passing={len(cands)} violators={violators} unique={len(uniq)}")
print("top3 CDR-H3:", [c['cdrs']['CDRH3'] for c in uniq[:3]])
print("fasta sha256:", hashlib.sha256(open(os.path.join(GEN,'wc_candidates.fasta'),'rb').read()).hexdigest())
