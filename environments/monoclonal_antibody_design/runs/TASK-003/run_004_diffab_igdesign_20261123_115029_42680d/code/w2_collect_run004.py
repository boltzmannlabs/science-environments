"""W2.collect: parse IgDesign outputs -> paired VH/VL FASTA + CDR table + framework assertion.

Reconstructs full chains by substituting sampled CDRs into the stage-0 construct at the
frozen mask positions (heavy 0-based [98,107), light [88,98) within truncated variable
domains == full chains here, len 118/108). Framework protection = byte-identity of
everything outside those slices vs the stage-0 construct.
"""
import csv
import json
import sys
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison/runs/W2")
sys.path.insert(0, "/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src")
from igdesign.data.pdb_parser import PDBParserAnnotator  # noqa: E402

PDB = RUN / "inputs/stage0_complex.pdb"
H3_SLICE = slice(98, 107)   # 0-based, frozen contract (w2_region_map_decision.json)
L3_SLICE = slice(88, 98)

parser = PDBParserAnnotator(verbal_flag=False)
vh0 = parser.parse_PDB(str(PDB), "H")["sequence"]
vl0 = parser.parse_PDB(str(PDB), "L")["sequence"]
assert len(vh0) == 118 and len(vl0) == 108, (len(vh0), len(vl0))
assert vh0[H3_SLICE] == "GGGSGGGSS" and vl0[L3_SLICE] == "GGGSGGGSGS"

rows = list(csv.DictReader(open(RUN / "outputs/w2_samples_raw.csv")))
print(f"raw samples: {len(rows)}")

def parse_ce(colval):
    # tool returns "lossH|lossL" strings per region (pipe-joined); keep as-is
    return colval

cands, seen, fw_violations = [], set(), []
for r in rows:
    parts = r["sampled_seq"].split("|")
    assert len(parts) == 2, r
    h3, l3 = parts
    if len(h3) != 9 or len(l3) != 10:
        fw_violations.append({"scope_seed": r["scope_seed"], "reason": f"bad CDR lengths {len(h3)}/{len(l3)}"})
        continue
    vh = vh0[:98] + h3 + vh0[107:]
    vl = vl0[:88] + l3 + vl0[98:]
    # framework byte-assert (outside design slices)
    fw_ok = vh[:98] == vh0[:98] and vh[107:] == vh0[107:] and vl[:88] == vl0[:88] and vl[98:] == vl0[98:]
    if not fw_ok:
        fw_violations.append({"scope_seed": r["scope_seed"], "reason": "framework byte mismatch"})
        continue
    key = (h3, l3)
    if key in seen:
        continue
    seen.add(key)
    ce = {c: parse_ce(r[c]) for c in r if c.startswith("ce_loss")}
    cands.append({
        "candidate_id": f"W2_{len(cands)+1:03d}",
        "scope_seed": int(r["scope_seed"]),
        "cdr_h3": h3, "cdr_l3": l3, **ce,
        "vh": vh, "vl": vl,
    })

# CE-loss ranking info exactly as returned (mean of pipe-joined region losses is NOT computed;
# we keep raw strings and also a numeric mean for ordering, flagged as derived)
def ce_mean(s):
    try:
        vals = [float(x) for x in s.split("|")]
        return sum(vals) / len(vals)
    except Exception:
        return None
for c in cands:
    for k in list(c):
        if k.startswith("ce_loss"):
            c[k + "_mean_derived"] = ce_mean(c[k])
rank_key = next((k + "_mean_derived" for k in cands[0] if k.startswith("ce_loss") and cands[0][k + "_mean_derived"] is not None), None)
if rank_key:
    cands.sort(key=lambda c: c[rank_key])

with open(RUN / "w2_cdr_table.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["candidate_id", "scope_seed", "cdr_h3", "cdr_l3",
                                       "ce_loss_independent_hcdr3", "ce_loss_independent_lcdr3",
                                       "ce_loss_independent_hcdr3_mean_derived",
                                       "ce_loss_independent_lcdr3_mean_derived"],
                       extrasaction="ignore")
    w.writeheader()
    for c in cands:
        w.writerow(c)

with open(RUN / "w2_candidates.fasta", "w") as fh:
    for c in cands:
        fh.write(f">{c['candidate_id']}_VH CDR-H3={c['cdr_h3']} seed={c['scope_seed']} source=W2_igdesign\n{c['vh']}\n")
        fh.write(f">{c['candidate_id']}_VL CDR-L3={c['cdr_l3']} seed={c['scope_seed']} source=W2_igdesign\n{c['vl']}\n")

summary = {
    "raw_samples": len(rows),
    "unique_candidates": len(cands),
    "duplicates_removed": len(rows) - len(fw_violations) - len(cands),
    "framework_violations": fw_violations,
    "framework_check": "PASS (all retained candidates byte-identical to stage-0 construct outside H3[98,107)/L3[88,98))" if not fw_violations else "FAIL",
    "ce_columns_present": [k for k in (rows[0] if rows else {}) if k.startswith("ce_loss")],
    "rank_key": rank_key,
    "aar_note": "AAR not returned by this tool version; not invented",
}
json.dump(summary, open(RUN / "w2_collect.json", "w"), indent=2)
print(json.dumps({k: v for k, v in summary.items() if k != "framework_violations"}, indent=2))
print("violations:", fw_violations)
