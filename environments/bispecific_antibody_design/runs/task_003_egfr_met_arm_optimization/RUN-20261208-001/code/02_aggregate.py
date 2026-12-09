#!/usr/bin/env python3
"""W1/W3/W4 aggregation + remote calibration + freeze (RUN-20261208-001).

Reads: local StaB-ddG panel/scan outputs, remote stability-binding-ddg CSVs,
1yy9.pdb, scan_vl_ab.pdb, W0 interface decomposition.
Writes (frozen, computed-values-only; NO published labels joined here):
  results/.../RUN-20261208-001/metrics_frozen.csv
  results/.../RUN-20261208-001/aggregation.json
  results/.../RUN-20261208-001/calibration.json
Sign convention (driver line 43, inherited from RUN-20261203-001):
  local pred_1: negative = stronger binding (stabilizing), positive = weaker.
  Remote stabddg output.csv DDG_values: same upstream model; sign relationship
  is CALIBRATED empirically on the shared position-92 singles, not assumed.
"""
import csv, json, math, os, hashlib, ast, datetime

ENV = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design"
TASK = "task_003_egfr_met_arm_optimization"
RUN = "RUN-20261208-001"
RUNS = f"{ENV}/runs/{TASK}/{RUN}"
RESULTS = f"{ENV}/results/{TASK}/{RUN}"
os.makedirs(RESULTS, exist_ok=True)

AA3 = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
       "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
       "THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

def pdb_chains(path):
    chains = {}
    for line in open(path):
        if line.startswith("ATOM"):
            ch = line[21]; resi = int(line[22:26]); icode = line[26]
            an = line[12:16].strip(); rn = line[17:20].strip()
            if an != "CA" or rn not in AA3: continue
            chains.setdefault(ch, []).append((resi, icode, AA3[rn]))
    out = {}
    for ch, res in chains.items():
        seq = "".join(a for _, _, a in res)
        nums = [r for r, _, _ in res]
        out[ch] = {"seq": seq, "n": len(seq), "first": nums[0], "last": nums[-1],
                   "contiguous": all(nums[i+1]-nums[i] == 1 for i in range(len(nums)-1)),
                   "resnums": nums}
    return out

def pearson(x, y):
    n = len(x)
    mx, my = sum(x)/n, sum(y)/n
    sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    if sx == 0 or sy == 0: return None
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/(sx*sy)

def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0]*len(v); i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and v[s[j+1]] == v[s[i]]: j += 1
        avg = (i+j)/2 + 1
        for k in range(i, j+1): r[s[k]] = avg
        i = j+1
    return r

def spearman(x, y):
    rx, ry = rank(x), rank(y)
    return pearson(rx, ry)

# ---------- 1. structures ----------
c1 = pdb_chains(f"{RUNS}/inputs/pdb/1yy9.pdb")
print("1yy9 chains:", {k: (v["n"], v["contiguous"]) for k, v in c1.items()})
VH = c1["D"]["seq"]; VL = c1["C"]["seq"]
assert len(VH) == 220 and len(VL) == 211
assert VH[52] == "S" and VH[99] == "T"          # D53=S, D100=T (0-based 52/99)
assert VL[91] == "N" and VL[92] == "N" and VL[95] == "T"  # C92,N93,T96
egfr = c1["A"]
print("EGFR chain A:", egfr["n"], "residues", egfr["first"], "-", egfr["last"])

ab = pdb_chains(f"{RUNS}/inputs/pdb/scan_vl_ab.pdb")
print("scan_vl_ab chains:", {k: (v["n"], v["first"], v["last"], v["contiguous"]) for k, v in ab.items()})
vlb = ab["B"]["seq"]
# variable-region identity check vs 1yy9 chain C
common = 0
for a, b in zip(VL, vlb):
    if a != b: break
    common += 1
print("VL(1yy9 C) vs chain B prefix identical residues:", common, "of", min(len(VL), len(vlb)))
assert vlb[91] == "N" and vlb[92] == "N" and vlb[95] == "T", "chain B panel positions != N92,N93,T96"
print("chain B pos92/93/96 =", vlb[91], vlb[92], vlb[95])

# ---------- 2. local results ----------
def load_local(path):
    rows = []
    for r in csv.DictReader(open(path)):
        muts = ast.literal_eval(r["Mutation"])
        rows.append({"muts": muts, "pred": float(r["pred_1"])})
    return rows

panel = load_local(f"{RUNS}/inputs/stabddg/output_panel/output.csv")
scan1 = load_local(f"{RUNS}/inputs/stabddg/output_scan1/output.csv")
scan2 = load_local(f"{RUNS}/inputs/stabddg/output_scan2/output.csv")
local = panel + scan1 + scan2
print("local rows: panel=%d scan1=%d scan2=%d total=%d" % (len(panel), len(scan1), len(scan2), len(local)))

def parse_mut(m):  # e.g. 'SD53R' -> chain,pos,wt,mut
    return m[1], int(m[2:-1]), m[0], m[-1]

local_by_key = {}
for r in local:
    key = tuple(sorted((parse_mut(m)[1], m[-1]) for m in r["muts"]))  # (pos,mut) pairs; chain from pos range
    r["key"] = key
    local_by_key[key] = r["pred"]

def chain_of_pos(pos): return "D" if pos >= 1000 else None  # placeholder; explicit below
POS_CHAIN = {53: "D", 100: "D", 92: "C", 93: "C", 96: "C"}

# panel identity verification vs expected
EXPECTED_PANEL = {("D",53,"S","R"): "C225-L", ("C",92,"N","Y"): "C225-M",
                  ("D",100,"T","D"): "C225-H1", ("C",93,"N","E"): "C225-H2",
                  ("C",96,"T","N"): "C225-H3"}
panel_map = {}
for r in panel:
    ms = r["muts"]
    if len(ms) == 1:
        ch, pos, wt, mu = parse_mut(ms[0])
        assert POS_CHAIN[pos] == ch
        name = EXPECTED_PANEL.get((ch, pos, wt, mu))
        assert name, f"unexpected panel single {ms}"
        panel_map[name] = {"pred": r["pred"], "mutation": ms[0]}
    else:
        assert sorted(ms) == sorted(["TD100D", "NC93E", "TC96N"]), ms
        panel_map["C225-H"] = {"pred": r["pred"], "mutation": "+".join(ms)}
assert set(panel_map) == {"C225-L","C225-M","C225-H1","C225-H2","C225-H3","C225-H"}
print("panel identity OK:", {k: round(v["pred"], 4) for k, v in panel_map.items()})

# ---------- 3. remote calibration ----------
def load_remote(path):
    return [(r["id"], r["MutatedSequences"], float(r["DDG_values"]))
            for r in csv.DictReader(open(path))]

def subs_vs_wt(seq, base, positions):
    out = {}
    for p in positions:
        i = p - 1
        if seq[i] != base[i]:
            out[p] = (base[i], seq[i])
    return out

# 3a. position-92 singles: remote vs local (shared 19 variants)
rem92 = load_remote(f"{RUNS}/inputs/remote_ddg/remote_ddg_pos92_singles.csv")
pos92_pairs, pos92_unmatched = [], []
for rid, seq, ddg in rem92:
    s = subs_vs_wt(seq, vlb, [92])
    assert len(s) == 1 and s[92][0] == "N", (rid, s)
    mu = s[92][1]
    key = ((92, mu),)
    if key in local_by_key:
        pos92_pairs.append((mu, ddg, local_by_key[key]))
    else:
        pos92_unmatched.append((rid, mu))
print("pos92 matched:", len(pos92_pairs), "unmatched:", pos92_unmatched)
rx = [p[1] for p in pos92_pairs]; ry = [p[2] for p in pos92_pairs]
cal92 = {"n": len(pos92_pairs),
         "pearson": pearson(rx, ry), "spearman": spearman(rx, ry),
         "mae": sum(abs(a-b) for a, b in zip(rx, ry))/len(rx),
         "sign_agreement": sum(1 for a, b in zip(rx, ry) if (a < 0) == (b < 0) and a != 0 and b != 0)/max(1, sum(1 for a, b in zip(rx, ry) if a != 0 and b != 0)),
         "remote_mean": sum(rx)/len(rx), "local_mean": sum(ry)/len(ry)}
# sign-flip check: correlate remote with (-local)
cal92["pearson_if_local_flipped"] = pearson(rx, [-b for b in ry])
print("calib pos92:", json.dumps({k: (round(v,4) if isinstance(v,float) else v) for k,v in cal92.items()}))

# 3b. trio: remote random 92/93/96 variants vs local additive estimate
rem_trio = load_remote(f"{RUNS}/inputs/remote_ddg/remote_ddg_trio_92_93_96.csv")
trio_rows = []
for rid, seq, ddg in rem_trio:
    s = subs_vs_wt(seq, vlb, [92, 93, 96])
    add = 0.0; ok = True; parts = []
    for p, (wt, mu) in sorted(s.items()):
        k = ((p, mu),)
        if k in local_by_key:
            add += local_by_key[k]; parts.append(f"{wt}{POS_CHAIN[p]}{p}{mu}")
        else:
            ok = False
    trio_rows.append({"id": rid, "remote_ddg": ddg, "local_additive": add if ok else None,
                      "subs": parts, "nsubs": len(s)})
matched = [t for t in trio_rows if t["local_additive"] is not None]
mx = [t["remote_ddg"] for t in matched]; my = [t["local_additive"] for t in matched]
cal_trio = {"n_submitted": len(rem_trio), "n_matched": len(matched),
            "pearson": pearson(mx, my) if len(matched) > 2 else None,
            "spearman": spearman(mx, my) if len(matched) > 2 else None,
            "mae_vs_additive": sum(abs(a-b) for a, b in zip(mx, my))/len(mx),
            "mean_epistasis_residual_remote_minus_additive": sum(a-b for a, b in zip(mx, my))/len(mx)}
print("calib trio:", json.dumps({k: (round(v,4) if isinstance(v,float) else v) for k,v in cal_trio.items()}))

# ---------- 4. saturation table + attenuation ranking ----------
singles = []
dec = json.load(open(f"{RESULTS}/interface_decomposition.json"))
cc = dec["contact_counts_by_position"]
# canonical saturation set = scan1+scan2 (95 unique singles); panel anchors are
# duplicated in scan1 (batch1 re-included the 6 anchors) -> use panel values only
# for panel_map, and scan rows for the singles table.
for r in scan1 + scan2:
    if len(r["muts"]) != 1: continue
    ch, pos, wt, mu = parse_mut(r["muts"][0])
    assert ch == POS_CHAIN[pos] and wt in "STN"
    singles.append({"chain": ch, "pos": pos, "wt": wt, "mut": mu, "pred": r["pred"],
                    "contact_pairs_4p5A": cc.get(f"{ch}{pos}", 0),
                    "region": "CDR-L3" if ch == "C" else ("CDR-H1" if pos == 53 else "CDR-H3"),
                    "introduces_cys": mu == "C", "mutation_string": f"{wt}{ch}{pos}{mu}"})
assert len({(s["chain"], s["pos"], s["mut"]) for s in singles}) == 95, "dup keys"
seen = set(); uniq = []
for s in singles:
    k = (s["chain"], s["pos"], s["mut"])
    if k in seen: continue
    seen.add(k); uniq.append(s)
n_dup = len(singles) - len(uniq)
singles = uniq
assert len(singles) == 95, len(singles)
singles.sort(key=lambda s: -s["pred"])  # most positive = most attenuating
print("top10 attenuating singles:")
for s in singles[:10]:
    print("  ", s["mutation_string"], round(s["pred"],3), "contacts", s["contact_pairs_4p5A"],
          "CYS!" if s["introduces_cys"] else "")
print("bottom5 (most strengthening):")
for s in singles[-5:]:
    print("  ", s["mutation_string"], round(s["pred"],3))

# ---------- 5. freeze outputs ----------
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
with open(f"{RESULTS}/metrics_frozen.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["frozen_at_utc", "class", "chain", "pos", "wt", "mut", "mutation_string",
                "local_ddg_kcal_mol", "contact_pairs_4p5A", "variant"])
    w.writerow([now, "WT_anchor", "-", "-", "-", "-", "WT", 0.0, "-", "WT_C225"])
    for name in ("C225-L","C225-M","C225-H1","C225-H2","C225-H3","C225-H"):
        v = panel_map[name]
        w.writerow([now, "panel", "-", "-", "-", "-", v["mutation"],
                    round(v["pred"], 6), "-", name])
    for s in singles:
        w.writerow([now, "scan_single", s["chain"], s["pos"], s["wt"], s["mut"],
                    s["mutation_string"], round(s["pred"], 6), s["contact_pairs_4p5A"], ""])

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

agg = {"frozen_at_utc": now,
       "sign_convention": "negative = stronger predicted EGFR-arm binding (driver x-1 applied; upstream StaB-ddG convention adopted per RUN-20261203-001 REPORT)",
       "local_row_counts": {"panel": len(panel), "scan1": len(scan1), "scan2": len(scan2),
                            "singles": len(singles)},
       "panel": panel_map,
       "calibration_pos92": cal92, "calibration_trio": cal_trio,
       "top10_attenuating": singles[:10],
       "structure_verification": {
           "1yy9": {k: {"n": v["n"], "contiguous": v["contiguous"]} for k, v in c1.items()},
           "scan_vl_ab": {k: {"n": v["n"], "contiguous": v["contiguous"]} for k, v in ab.items()},
           "vl_prefix_identical_residues": common},
       "remote_inputs": {
           "pos92_job_doc_id": "6b1807fe041873deb9fa4ae4",
           "trio_job_doc_id": "6b1807f78d17abb723d7dbc0",
           "prodigy_models_job_doc_id": "6b180837bb060b9fb9af5ef0",
           "prodigy_crystal_job_doc_id": "6b18082e041873deb9fa4b04 (FAILED: no valid rows)"}}
json.dump(agg, open(f"{RESULTS}/aggregation.json", "w"), indent=1)
json.dump({"pos92": cal92, "trio": cal_trio,
           "pos92_pairs": [{"mut": p[0], "remote": p[1], "local": p[2]} for p in pos92_pairs],
           "trio_rows": trio_rows}, open(f"{RESULTS}/calibration.json", "w"), indent=1)
print("frozen:", sha(f"{RESULTS}/metrics_frozen.csv")[:16], "agg:", sha(f"{RESULTS}/aggregation.json")[:16])
print("DONE_02")
