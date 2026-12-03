#!/usr/bin/env python
"""Build the candidate shortlist + designed_sequences.fasta for task_017."""
import json, pandas as pd, hashlib, os

T = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign"
OUT = os.path.join(T, "results", "tnfrsf9_results")
os.makedirs(OUT, exist_ok=True)

vhvl = json.load(open("/home/boltzmann10/.sci/cache/scratch/tnfrsf9/vhvl_var.json"))
VH = vhvl["heavy"]["var_seq"]
VL = vhvl["light"]["var_seq"]
NATIVE = {"hcdr1": "GYSFSTYW", "hcdr2": "IYPGDSYT", "hcdr3": "ARGYGIFDY"}
POS = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 105)}

def build_vh(h1, h2, h3):
    s = list(VH)
    for r, (a, b) in POS.items():
        seq = h1 if r == "hcdr1" else h2 if r == "hcdr2" else h3
        assert len(seq) == b - a, f"{r} len {len(seq)} != {b-a}"
        s[a:b] = list(seq)
    return "".join(s)

def mut_count(a, b):
    return sum(x != y for x, y in zip(a, b))

def loss_of(row, scope):
    cols = [c for c in row.index if c.startswith("ce_loss_independent_hcdr")]
    vals = [float(row[c]) for c in cols if pd.notna(row[c])]
    return sum(vals) / len(vals) if vals else float("nan")

rows = []
for scope, path in [
    ("hcdr3_only", f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr3_only_results.csv"),
    ("hcdr123", f"{T}/runs/20261112_tnfrsf9_igdesign_reconstruction/hcdr123_results.csv"),
]:
    df = pd.read_csv(path)
    for i, row in df.iterrows():
        h1 = row["hcdr1"] if "hcdr1" in df and scope == "hcdr123" else NATIVE["hcdr1"]
        h2 = row["hcdr2"] if "hcdr2" in df and scope == "hcdr123" else NATIVE["hcdr2"]
        h3 = row["hcdr3"]
        vh = build_vh(h1, h2, h3)
        # per-CDR AAR vs native
        aar = {r: 1 - mut_count(getattr(row, r) if r in df.columns else NATIVE[r], NATIVE[r]) / len(NATIVE[r]) for r in POS}
        rows.append({
            "scope": scope, "sample_idx": i,
            "HCDR1": h1, "HCDR2": h2, "HCDR3": h3,
            "VH": vh, "VL": VL,
            "mutations_vs_reference": sum(mut_count(g, NATIVE[r]) for r, g in [("hcdr1",h1),("hcdr2",h2),("hcdr3",h3)]),
            "independent_loss": loss_of(row, scope),
            "aar_hcdr1": aar["hcdr1"], "aar_hcdr2": aar["hcdr2"], "aar_hcdr3": aar["hcdr3"],
            "exact_native": (h1, h2, h3) == tuple(NATIVE.values()),
        })

alldf = pd.DataFrame(rows)
# dedupe on CDR triple, keep lowest loss
dedup = alldf.sort_values("independent_loss").drop_duplicates(["HCDR1", "HCDR2", "HCDR3"], keep="first").copy()

# rank within each scope by independent loss
short = []
for scope in ["hcdr3_only", "hcdr123"]:
    sub = dedup[dedup.scope == scope].sort_values("independent_loss").head(20)
    for rk, (_, r) in enumerate(sub.iterrows(), 1):
        short.append(r)
shortdf = pd.DataFrame(short)
shortdf.insert(0, "rank", range(1, len(shortdf) + 1))

# reference control row
ref = {"scope": "reference", "rank": 0, "HCDR1": NATIVE["hcdr1"], "HCDR2": NATIVE["hcdr2"], "HCDR3": NATIVE["hcdr3"],
       "VH": VH, "VL": VL, "mutations_vs_reference": 0, "independent_loss": float("nan"),
       "aar_hcdr1": 1.0, "aar_hcdr2": 1.0, "aar_hcdr3": 1.0, "exact_native": True}
out_df = pd.concat([pd.DataFrame([ref]), shortdf], ignore_index=True)
out_df["seq_hash"] = out_df.VH.apply(lambda s: hashlib.md5(s.encode()).hexdigest()[:12])
out_df.to_csv(os.path.join(OUT, "shortlist.csv"), index=False)

# FASTA
with open(os.path.join(OUT, "designed_sequences.fasta"), "w") as f:
    for _, r in out_df.iterrows():
        sc, rk, mut = r["scope"], r["rank"], r["mutations_vs_reference"]
        tag = "reference_utomilumab" if sc == "reference" else f"{sc}_rank{int(rk)}_mut{int(mut)}"
        f.write(f">{tag} scope={sc} rank={rk} mutations={mut} hash={r['seq_hash']} | VH_var(1-116)+VL_var(1-109)\n")
        f.write(r["VH"] + "\n" + r["VL"] + "\n")

print("distinct candidates total:", len(dedup))
print("shortlist rows:", len(out_df))
print(out_df[["scope","rank","HCDR1","HCDR2","HCDR3","mutations_vs_reference","independent_loss"]].head(25).to_string())
print("saved to", OUT)
