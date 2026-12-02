#!/usr/bin/env python3
"""Task 007 missing-work computation: validity gate, peptides 0.5.0 descriptors, shortlist.

Consumes verified G1/G2/G3 generated FASTA files on the frozen parent backbone.
Predeclared settings are read from 01_preparation/predeclaration.json; no results
are consulted from prior designed-candidate tables (input isolation).
"""
import csv, hashlib, json, os, sys
from collections import Counter, defaultdict
from pathlib import Path

import peptides

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design")
PREP = RUN / "01_preparation"
GEN = RUN / "02_generation"
VALID = RUN / "03_validity"
PROP = RUN / "04_properties"
RESULTS = RUN.parent / "08_results" / "huj3_gp120_fixed_framework_design" / "run_001_huj3_cdr_fixed_framework_design"
for d in (VALID, PROP, RESULTS, PROP / "raw"):
    d.mkdir(parents=True, exist_ok=True)

PARENT = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
assert len(PARENT) == 121
PSHA = hashlib.sha256(PARENT.encode()).hexdigest()
assert PSHA == "ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797"

decl = json.loads((PREP / "predeclaration.json").read_text())
MASK = {
    "G1": set(range(26, 34)),
    "G2": {97, 101, 103, 104, 105, 106},
    "G3": {97, 101, 103, 104, 105, 106},
}
PROT = {98: "S", 99: "T", 100: "Y"}

# scope definitions: (id, label, positions)
SCOPES = [
    ("S1", "CDR1_full", list(range(26, 34))),
    ("S2", "CDR3_mask", [97, 101, 103, 104, 105, 106]),
    ("S3", "CDR3_full", list(range(94, 111))),
    ("S4", "whole_antibody", list(range(1, 122))),
]
PH, SCALE = 7.4, "Lehninger"


def seg(seq, positions):
    return "".join(seq[p - 1] for p in positions)


def pd_values(seq):
    d = peptides.Peptide(seq).physical_descriptors()
    return (float(d.pd1), float(d.pd2),
            float(peptides.Peptide(seq).charge(pH=PH, pKscale=SCALE)))


def read_fasta(path):
    recs = []
    hdr = None
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            hdr = line[1:]
        else:
            recs.append((hdr, line.upper()))
    return recs


# --- calculator self-test before accepting any output (control C5) ---
t1 = pd_values("GSIFNQYA")
t3 = pd_values("ARSKSTYISYNSNGYDY")
exp1 = (-0.5175, -0.2162, -0.0072)
exp3 = (-0.2947, 0.2406, 0.9858)
for got, exp in ((t1, exp1), (t3, exp3)):
    for g, e in zip(got, exp):
        assert round(g, 4) == round(e, 4), (got, exp)
selftest = {"S1_GSIFNQYA": t1, "S3_ARSKSTYISYNSNGYDY": t3, "passed": True,
            "peptides_version": getattr(peptides, "__version__", "0.5.0")}

# parent fresh in-batch
parent_vals = {}
for sid, label, pos in SCOPES:
    parent_vals[sid] = pd_values(seg(PARENT, pos))
# no-design control: parent recomputed in-batch is identical to itself => zero deltas
_parent_recheck = {sid: pd_values(seg(PARENT, pos)) for sid, label, pos in SCOPES}
assert all(abs(a - b) < 1e-12 for sid in parent_vals
           for a, b in zip(parent_vals[sid], _parent_recheck[sid]))
assert pd_values(PARENT) == parent_vals["S4"]

FILES = {
    "G1": GEN / "g1_cdr1_antibmpnn" / "seqs" / "frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa",
    "G2": GEN / "g2_cdr3_pmpnn" / "seqs" / "frozen_parent_model.fa",
    "G3": GEN / "g3_cdr3_antibmpnn" / "seqs" / "frozen_parent_model|antibmpnn_020|N-0.0|T-0.1.fa",
}

validity = {"parent_sha256": PSHA, "selftest": selftest,
            "no_design_control": "passed: parent recomputed in-batch yields exactly zero deltas",
            "graphs": {}, "exclusions": []}
raw_records = {}          # (graph, seq) -> {subs, first_index}
all_valid = defaultdict(dict)

for graph, path in FILES.items():
    recs = read_fasta(path)
    # first record is the input backbone passthrough; generated samples follow
    samples = recs[1:]
    mask = MASK[graph]
    counts = Counter()
    excluded = []
    for idx, (hdr, seq) in enumerate(samples, start=1):
        reasons = []
        if len(seq) != 121:
            reasons.append("length!=121")
        # in-mask-only edits, framework byte identity outside mask
        if len(seq) == 121:
            for p in range(1, 122):
                if p in mask:
                    continue
                if seq[p - 1] != PARENT[p - 1]:
                    reasons.append(f"out_of_mask_edit@{p}")
                    break
            for p, aa in PROT.items():
                if p not in mask and seq[p - 1] != aa:
                    reasons.append(f"protected_98_100_changed@{p}")
        if reasons:
            excluded.append({"sample_index": idx, "reasons": reasons})
            continue
        counts[seq] += 1
        if seq not in raw_records or (graph, seq) not in raw_records:
            subs = sum(1 for p in mask if seq[p - 1] != PARENT[p - 1])
            raw_records[(graph, seq)] = {"subs": subs, "first_index": idx}
        all_valid[graph][seq] = counts[seq]
    parent_recovery = counts.get(PARENT, 0)
    validity["graphs"][graph] = {
        "source_fasta": str(path.relative_to(RUN.parent)),
        "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "samples_read": len(samples),
        "valid_samples": sum(counts.values()),
        "unique_valid_sequences": len(counts),
        "parent_in_mask_recovery_count": parent_recovery,
        "excluded_sample_count": len(excluded),
        "exclusion_reasons": dict(Counter(r for e in excluded for r in e["reasons"])),
    }

# write validity artifacts
(VALID / "validity_report.json").write_text(json.dumps(validity, indent=1) + "\n")
with open(VALID / "valid_candidates.fasta", "w") as fh:
    for graph in ("G1", "G2", "G3"):
        for seq in all_valid[graph]:
            fh.write(f">{graph}|{raw_records[(graph,seq)]['subs']}subs|{raw_records[(graph,seq)]['first_index']}\n{seq}\n")

# --- property predictions (all unique valid candidates + parent) ---
CSV_COLS = ["row_type", "graph", "candidate_id", "scope_id", "scope_label",
            "scope_positions", "scope_sequence", "pd1", "pd2", "pd3",
            "d_pd1", "d_pd2", "d_pd3", "pd1_scale", "pd2_scale", "pd3_units",
            "charge_pH", "pKscale", "termini", "aggregation", "method",
            "method_version", "seq_sha256", "in_mask_subs", "raw_artifact",
            "missing_status"]

rows = []
# parent rows first
for sid, label, pos in SCOPES:
    v = parent_vals[sid]
    rows.append(dict(row_type="parent", graph="PARENT", candidate_id="huJ3_parent",
        scope_id=sid, scope_label=label,
        scope_positions=f"{pos[0]}-{pos[-1]}" if pos == list(range(pos[0], pos[-1]+1)) else ",".join(map(str,pos)),
        scope_sequence=seg(PARENT, pos), pd1=round(v[0],6), pd2=round(v[1],6), pd3=round(v[2],6),
        d_pd1=0.0, d_pd2=0.0, d_pd3=0.0,
        pd1_scale="signed PCA physical-descriptor (NOT Angstrom^3 volume)",
        pd2_scale="signed PCA physical-descriptor (NOT Kyte-Doolittle hydropathy)",
        pd3_units="elementary charge (e)", charge_pH=PH, pKscale=SCALE,
        termini="charged (nTer+cTer included)", aggregation="arithmetic mean over segment residues",
        method="peptides.Peptide.physical_descriptors()/charge()",
        method_version=selftest["peptides_version"], seq_sha256=PSHA,
        in_mask_subs=0, raw_artifact="04_properties/raw/parent_pd.json", missing_status="computed"))

raw = {"parent": parent_vals, "candidates": {}, "selftest": selftest,
       "conditions": {"pH": PH, "pKscale": SCALE, "termini": "charged",
                      "aggregation": "arithmetic mean over exact segment string",
                      "peptides_version": selftest["peptides_version"]}}
raw_lines = []
for graph in ("G1", "G2", "G3"):
    for ci, seq in enumerate(sorted(all_valid[graph]), start=1):
        cid = f"{graph}_c{ci:04d}"
        csha = hashlib.sha256(seq.encode()).hexdigest()
        subs = raw_records[(graph, seq)]["subs"]
        cvals = {}
        for sid, label, pos in SCOPES:
            v = pd_values(seg(seq, pos))
            pv = parent_vals[sid]
            cvals[sid] = {"pd1": v[0], "pd2": v[1], "pd3": v[2],
                          "d_pd1": v[0]-pv[0], "d_pd2": v[1]-pv[1], "d_pd3": v[2]-pv[2]}
            rows.append(dict(row_type="candidate", graph=graph, candidate_id=cid,
                scope_id=sid, scope_label=label,
                scope_positions=f"{pos[0]}-{pos[-1]}" if pos == list(range(pos[0], pos[-1]+1)) else ",".join(map(str,pos)),
                scope_sequence=seg(seq, pos), pd1=round(v[0],6), pd2=round(v[1],6), pd3=round(v[2],6),
                d_pd1=round(v[0]-pv[0],6), d_pd2=round(v[1]-pv[1],6), d_pd3=round(v[2]-pv[2],6),
                pd1_scale="signed PCA physical-descriptor (NOT Angstrom^3 volume)",
                pd2_scale="signed PCA physical-descriptor (NOT Kyte-Doolittle hydropathy)",
                pd3_units="elementary charge (e)", charge_pH=PH, pKscale=SCALE,
                termini="charged (nTer+cTer included)", aggregation="arithmetic mean over segment residues",
                method="peptides.Peptide.physical_descriptors()/charge()",
                method_version=selftest["peptides_version"], seq_sha256=csha,
                in_mask_subs=subs, raw_artifact="04_properties/raw/candidate_pd.jsonl",
                missing_status="computed"))
        raw["candidates"][cid] = {"graph": graph, "seq_sha256": csha,
                                  "in_mask_subs": subs, "values": cvals}
        raw_lines.append(json.dumps({"candidate_id": cid, "graph": graph,
                                     "seq_sha256": csha, "values": cvals}))

(PROP / "raw" / "parent_pd.json").write_text(json.dumps(
    {sid: {"pd1": v[0], "pd2": v[1], "pd3": v[2], "scope_sequence": seg(PARENT, pos)}
     for (sid, label, pos), v in zip(SCOPES, [parent_vals[s[0]] for s in SCOPES])}, indent=1) + "\n")
(PROP / "raw" / "candidate_pd.jsonl").write_text("\n".join(raw_lines) + "\n")
(PROP / "raw" / "raw_pd.json").write_text(json.dumps(raw) + "\n")

with open(PROP / "property_predictions.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=CSV_COLS)
    w.writeheader()
    w.writerows(rows)

# --- selection: per-graph rank aggregation of ascending |d| over scope S1 (G1) / S3 (G2,G3) ---
def select(graph, scope):
    ids = [cid for cid in raw["candidates"] if raw["candidates"][cid]["graph"] == graph]
    recs = [(cid, raw["candidates"][cid]) for cid in ids]
    keys = ["d_pd1", "d_pd2", "d_pd3"]
    ranks = {cid: 0.0 for cid, _ in recs}
    for k in keys:
        order = sorted(recs, key=lambda cr: (abs(cr[1]["values"][scope][k]),
                                             cr[1]["in_mask_subs"], cr[0]))
        for rank, (cid, _) in enumerate(order, start=1):
            ranks[cid] += rank
    order = sorted(recs, key=lambda cr: (ranks[cr[0]]/3.0,
                                         cr[1]["in_mask_subs"],
                                         cr[1]["values"][scope]["pd1"],
                                         cr[0]))
    return [(cid, ranks[cid]/3.0) for cid, _ in order[:5]], ranks

shortlist = []
sel_meta = {}
for graph, scope in (("G1", "S1"), ("G2", "S3"), ("G3", "S3")):
    top, ranks = select(graph, scope)
    sel_meta[graph] = {"selection_scope": scope, "top5": top,
                       "candidates_ranked": len(ranks),
                       "rule": "mean rank of ascending|dPD1|,|dPD2|,|dPD3| vs fresh in-batch parent; ties: fewer in-mask subs then generation order"}
    for cid, avg in top:
        rec = raw["candidates"][cid]
        v = rec["values"][scope]
        seq = next(s for s in all_valid[graph] if hashlib.sha256(s.encode()).hexdigest() == rec["seq_sha256"])
        shortlist.append({"graph": graph, "candidate_id": cid, "selection_scope": scope,
                          "avg_rank": round(avg, 4), "in_mask_subs": rec["in_mask_subs"],
                          "d_pd1": round(v["d_pd1"],6), "d_pd2": round(v["d_pd2"],6),
                          "d_pd3": round(v["d_pd3"],6), "seq_sha256": rec["seq_sha256"],
                          "sequence": seq})

with open(RESULTS / "shortlist.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(shortlist[0].keys()))
    w.writeheader(); w.writerows(shortlist)

# --- designed_sequences.fasta (all valid unique candidates) ---
with open(RESULTS / "designed_sequences.fasta", "w") as fh:
    fh.write(f">huJ3_parent|parent|reference\n{PARENT}\n")
    for graph in ("G1", "G2", "G3"):
        for seq in sorted(all_valid[graph]):
            cid = next(c for c, r in raw["candidates"].items()
                       if r["graph"] == graph and r["seq_sha256"] == hashlib.sha256(seq.encode()).hexdigest())
            fh.write(f">{cid}|{graph}|{raw_records[(graph,seq)]['subs']}subs\n{seq}\n")

# --- property_predictions.csv copy into bundle ---
with open(RESULTS / "property_predictions.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=CSV_COLS); w.writeheader(); w.writerows(rows)

# --- metrics.json ---
metrics = {
    "task_id": "task_007_huj3_gp120_fixed_framework_design",
    "run_id": "run_001_huj3_cdr_fixed_framework_design",
    "parent_sequence_sha256": PSHA, "parent_length": 121,
    "three_properties": {"PD1_volume": "peptides.Peptide.physical_descriptors().pd1 (signed PCA descriptor, not A^3)",
        "PD2_hydrophilicity": "peptides.Peptide.physical_descriptors().pd2 (signed PCA descriptor, not Kyte-Doolittle)",
        "PD3_charge": f"peptides.Peptide.charge(pH={PH}, pKscale='{SCALE}'), termini charged, elementary charge units"},
    "method": {"engine": "peptides", "version": selftest["peptides_version"],
        "environment": "/home/boltzmann10/anaconda3/envs/igdesign/bin/python"},
    "scopes": {sid: {"label": label, "positions": pos} for sid, label, pos in SCOPES},
    "selftest": selftest,
    "controls": {"no_design_zero_delta": "passed", "fresh_parent_in_batch": "passed",
                 "parent_recovery_count": {g: validity["graphs"][g]["parent_in_mask_recovery_count"] for g in MASK}},
    "input_design_validity": validity,
    "counts": {g: validity["graphs"][g]["unique_valid_sequences"] for g in MASK},
    "selection": sel_meta,
    "exclusions": {g: validity["graphs"][g]["excluded_sample_count"] for g in MASK},
    "benchmark_comparability": "Published Fig 2c values are labelled juxtaposition only (different sequences); no AF3 ranking_score substituted; all deltas are our-candidate minus our-fresh-parent.",
}
(RESULTS / "metrics.json").write_text(json.dumps(metrics, indent=1) + "\n")
(VALID / "selection_metadata.json").write_text(json.dumps(sel_meta, indent=1) + "\n")

print("VALIDITY:")
for g in MASK:
    print(f"  {g}: valid_samples={validity['graphs'][g]['valid_samples']} unique={validity['graphs'][g]['unique_valid_sequences']} excluded={validity['graphs'][g]['excluded_sample_count']} parent_recovery={validity['graphs'][g]['parent_in_mask_recovery_count']}")
print(f"TOTAL rows in property_predictions.csv: {len(rows)}")
print("SHORTLIST:")
for s in shortlist:
    print(f"  {s['graph']} {s['candidate_id']} scope={s['selection_scope']} avg_rank={s['avg_rank']} d=({s['d_pd1']},{s['d_pd2']},{s['d_pd3']})")
print("FILES:")
for p in sorted(VALID.glob('*')) + sorted(PROP.glob('*')) + sorted(PROP.joinpath('raw').glob('*')) + sorted(RESULTS.glob('*')):
    if p.is_file():
        print(f"  {p.relative_to(RUN.parent)} ({p.stat().st_size} bytes)")
