#!/usr/bin/env python3
"""Bundle verification V2-V7 for task_001 her2_results (reviewer sa-0-fbb622c0).
Cheap local checks only: parse, hash, cross-reference. No GPU, no jobs."""
import csv, hashlib, json, os, sys

ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization"
B = os.path.join(ROOT, "her2_results")
results = {}
def check(v, name, ok, evidence):
    results.setdefault(v, []).append((name, bool(ok), evidence))
    print(f"[{v}] {'PASS' if ok else 'FAIL'} {name} :: {evidence}")

# ---------- V2: FASTA ----------
fasta_path = os.path.join(B, "designed_sequences.fasta")
ids, seqs, order = [], {}, []
cur = None
for line in open(fasta_path):
    line = line.strip()
    if line.startswith(">"):
        cur = line[1:].split()[0]
        order.append(cur); ids.append(cur); seqs[cur] = []
    elif line:
        seqs[cur].append(line)
seqs = {k: "".join(v) for k, v in seqs.items()}
check("V2", "record count == 89", len(order) == 89, f"{len(order)} records")
check("V2", "unique IDs", len(set(order)) == len(order), f"{len(set(order))} unique / {len(order)}")
lens = {k: len(v) for k, v in seqs.items()}
bad_len = {k: l for k, l in lens.items() if l != 120 + 107}
check("V2", "all concatenated VH+VL length == 227 (120+107)", not bad_len, f"bad={list(bad_len.items())[:5]}" if bad_len else "all 89 == 227")
# pairing: 89 records = 88 candidates (VH+VL) + 1 reference (VH+VL)? Check header annotations instead
hdr_sample = [l for l in open(fasta_path) if l.startswith(">")][:4]
print("  header sample:", [h.strip()[:80] for h in hdr_sample])
ref_in = [i for i in order if "reference" in i.lower()]
check("V2", "reference record present", len(ref_in) == 1, f"{ref_in}")
w1 = [i for i in order if "-W1-" in i]; w2 = [i for i in order if "-W2-" in i]
check("V2", "lane split 8 W1 + 80 W2 + 1 ref", len(w1) == 8 and len(w2) == 80 and len(ref_in) == 1, f"W1={len(w1)} W2={len(w2)} ref={len(ref_in)}")

# ---------- V3: metrics.json ----------
m = json.load(open(os.path.join(B, "metrics.json")))
cands = {c["candidate_id"]: c for c in m["candidates"]}
ref = m["reference"]
def seq_sha(vh, vl):
    return hashlib.sha256(f"{vh}\n{vl}\n".encode()).hexdigest()
# figure out per-record FASTA structure: single record per design or two records?
# 89 records / 89 designs => one record per design; check VH/VL split inside metrics vs FASTA
spot_ok, spot_detail = 0, []
ref_fasta = seqs.get("reference_trastuzumab", "")
test_ids = ["reference_trastuzumab", "T001-W1-C001", "T001-W1-C008", "T001-W2-C001", "T001-W2-C040", "T001-W2-C080"]
for cid in test_ids:
    rec = ref if cid == "reference_trastuzumab" else cands.get(cid)
    fseq = seqs.get(cid)
    if rec is None or fseq is None:
        spot_detail.append(f"{cid}: MISSING ({'metrics' if rec is None else 'fasta'})"); continue
    vh, vl = rec.get("VH"), rec.get("VL")
    if vh and vl:
        concat_ok = (vh + vl) == fseq
        sha_ok = seq_sha(vh, vl) == rec.get("sequence_sha256")
    else:
        vh_sha = hashlib.sha256(vh.encode()).hexdigest() if vh else None
        concat_ok = None; sha_ok = rec.get("sequence_sha256") == seq_sha(fseq[:120], fseq[120:])
    spot_detail.append(f"{cid}: concat={concat_ok} seq_sha={sha_ok}")
    if sha_ok: spot_ok += 1
check("V3", "metrics parses + spot-check >=5 sequence_sha256 match FASTA", spot_ok >= 5, f"{spot_ok}/{len(test_ids)} matched; " + "; ".join(spot_detail))
# unavailable scores with reason
n_unavail = sum(1 for c in m["candidates"] if c.get("interaction_score") == "unavailable" and c.get("interaction_score_reason"))
check("V3", "all 88 candidate scores unavailable+reason", n_unavail == 88, f"{n_unavail}/88")
check("V3", "reference score unavailable+reason", ref.get("interaction_score") == "unavailable" and bool(ref.get("interaction_score_reason")), str(ref.get("interaction_score")))
# provenance paths exist + sha match
prov_ok, prov_detail = 0, []
for key, p in m["provenance"].items():
    if isinstance(p, dict) and "path" in p:
        ap = os.path.join(ROOT, p["path"])
        if not os.path.exists(ap):
            prov_detail.append(f"{key}: MISSING {p['path']}"); continue
        h = hashlib.sha256(open(ap, "rb").read()).hexdigest()
        ok = h == p.get("sha256")
        prov_detail.append(f"{key}: exists sha_match={ok}")
        if ok: prov_ok += 1
n_prov = sum(1 for v in m["provenance"].values() if isinstance(v, dict) and "path" in v)
check("V3", "provenance artifacts exist + sha256 match (>=3 checked)", prov_ok >= 3 and prov_ok == n_prov, f"{prov_ok}/{n_prov}; " + "; ".join(prov_detail))
# frozen mask/threshold context
txt = json.dumps(m)
has_mask = ("mask" in txt) or ("cdr" in txt.lower())
check("V3", "frozen mask/threshold context recorded", has_mask and m.get("positive_control_failure", {}).get("verdict") == "FAIL", f"positive_control_failure.verdict={m.get('positive_control_failure',{}).get('verdict')}; counts={m.get('counts')}")

# ---------- V4: shortlist.csv ----------
rows = list(csv.DictReader(open(os.path.join(B, "shortlist.csv"))))
hdr = open(os.path.join(B, "shortlist.csv")).readline().strip()
check("V4", "shortlist parses with expected header", "candidate_id" in rows[0] and "exclusion_reason" in rows[0], hdr[:100])
eligible = [r for r in rows if r.get("rank") not in ("", None) and str(r.get("rank")).strip() != ""]
check("V4", "empty eligible set (no ranked rows)", len(eligible) == 0, f"{len(eligible)} ranked rows")
n_reason = sum(1 for r in rows if str(r.get("exclusion_reason", "")).strip())
check("V4", "every row has exclusion reason", n_reason == len(rows), f"{n_reason}/{len(rows)}")
n_unavail_s = sum(1 for r in rows if r.get("interaction_score_delta_vs_reference") == "unavailable")
check("V4", "all deltas unavailable (Branch C)", n_unavail_s == len(rows), f"{n_unavail_s}/{len(rows)}")
check("V4", "row count 89 (ref + 88)", len(rows) == 89, f"{len(rows)}")
w1_rows = [r for r in rows if r.get("lane") == "W1"]
check("V4", "W1 exclusion cites positive-control failure", all("positive control failed" in r["exclusion_reason"] for r in w1_rows), f"{len(w1_rows)} W1 rows")

# ---------- V5: benchmark firewall ----------
brows = list(csv.DictReader(open(os.path.join(B, "benchmark_comparison.csv"))))
pub_vals = {"-94.8663", "-92.6947", "-49.6996", "-48.9576"}
leak = []
for r in brows:
    for f in ("new_run_value", "new_run_units"):
        if str(r.get(f, "")).strip() in pub_vals:
            leak.append(f"{r['metric']}.{f}={r[f]}")
check("V5", "no published REU value in any new-run field", not leak, f"leaks={leak}" if leak else f"{len(brows)} rows clean; new_run_value values={set(r['new_run_value'] for r in brows)}")
check("V5", "every benchmark row has comparability_decision", all(str(r.get("comparability_decision", "")).strip() for r in brows), "; ".join(r["comparability_decision"][:40] for r in brows))
# Ab-SELDON names/sequences absent
seldon_names = ["FINAL_001_1n8z-frk-reduced_div6_000024", "FINAL_001_1n8z-frk-reduced_ran4_000015", "FINAL_001", "1n8z-frk-reduced"]
fasta_txt = open(fasta_path).read()
hits = [n for n in seldon_names if n in fasta_txt]
check("V5", "no Ab-SELDON optimized-design name in FASTA IDs", not hits, f"hits={hits}" if hits else "none of the Ab-SELDON final IDs present")
all_ids_txt = " ".join(order)
hits2 = [n for n in seldon_names if n in all_ids_txt]
check("V5", "candidate ID space free of published endpoint IDs", not hits2, f"hits={hits2}" if hits2 else "clean")

# ---------- V6: cross-check report vs branch evidence ----------
ba = json.load(open(os.path.join(ROOT, "execution/run_001/evaluation/branch_a_decision.json")))
bb = json.load(open(os.path.join(ROOT, "execution/run_001/evaluation/branch_b_decision.json")))
pr = json.load(open(os.path.join(ROOT, "execution/run_001/evaluation/logs/pilot_report.json")))
report = open(os.path.join(B, "report.md")).read()
a_skipped = "skip" in json.dumps(ba).lower()
b_unusable = all(k in json.dumps(bb).lower() for k in ["gearbind", "deeprank"])
check("V6", "branch_a_decision.json records skip (ESM checkpoint absent)", a_skipped, json.dumps(ba.get("decision", ba))[:150])
check("V6", "branch_b_decision.json covers GearBind + DeepRank-AB", b_unusable, json.dumps(bb.get("decision", bb))[:150])
pc = pr.get("positive_control", pr)
pr_txt = json.dumps(pr)
retention_fail = ("0.00" in pr_txt) or ("fail" in pr_txt.lower())
check("V6", "pilot_report.json records retention 0.00 / FAIL", retention_fail, str(list(pr.keys()))[:200])
for needle, label in [("292", "292 H103-Cys rejections"), ("Branch C", "Branch C decision"),
                      ("computational", "computational-only disclaimer"), ("unresolved", "unresolved evidence")]:
    check("V6", f"report.md documents {label}", needle.lower() in report.lower(), f"found '{needle}'")
ss = json.load(open(os.path.join(ROOT, "execution/run_001/evaluation/seq_screens/seq_screens.json")))
n_screened = len(ss) if isinstance(ss, (list, dict)) else 0
if isinstance(ss, dict):
    n_screened = len(ss.get("candidates", ss.get("records", ss)))
check("V6", "seq_screens covers 89 (88+ref)", n_screened == 89 or "89" in json.dumps(ss)[:2000], f"seq_screens entries~{n_screened}; type={type(ss).__name__}")

# ---------- V7: raw artifacts ----------
need = ["execution/run_001/evaluation/raw", "execution/run_001/evaluation/pilot",
        "execution/run_001/evaluation/seq_screens", "execution/run_001/w1_generation",
        "execution/run_001/ladder"]
missing = [d for d in need if not os.path.isdir(os.path.join(ROOT, d)) or not os.listdir(os.path.join(ROOT, d))]
check("V7", "all 5 supporting dirs exist non-empty", not missing, f"missing={missing}" if missing else "all present and non-empty")
cifs = []
for dp, _, fn in os.walk(os.path.join(ROOT, "execution/run_001/evaluation/pilot")):
    cifs += [os.path.join(dp, f) for f in fn if f.endswith((".cif", ".pdb"))]
check("V7", "pilot structure files (CIF/PDB) present", len(cifs) >= 3, f"{len(cifs)} files: {[os.path.basename(c) for c in cifs[:6]]}")
w1f = os.path.join(ROOT, "execution/run_001/w1_generation/w1_candidates.fasta")
lf = os.path.join(ROOT, "execution/run_001/ladder/ladder_candidates.fasta")
check("V7", "w1 + ladder FASTAs present", os.path.exists(w1f) and os.path.exists(lf), f"w1={os.path.exists(w1f)} ladder={os.path.exists(lf)}")
meta = [os.path.join(dp, f) for dp, _, fn in os.walk(os.path.join(ROOT, "execution/run_001/w1_generation")) for f in fn if f.endswith(".json")]
lmeta = [os.path.join(dp, f) for dp, _, fn in os.walk(os.path.join(ROOT, "execution/run_001/ladder")) for f in fn if f.endswith(".json")]
check("V7", "w1/ladder metadata present", len(meta) >= 1 and len(lmeta) >= 1, f"w1 json={len(meta)} ladder json={len(lmeta)}")

json.dump(results, open(os.path.join(ROOT, "review", "bundle_verification.detail.json"), "w"), indent=1)
fails = [(v, n) for v, lst in results.items() for n, ok, _ in lst if not ok]
print("\nTOTAL:", sum(len(l) for l in results.values()), "checks,", len(fails), "failures", fails)
sys.exit(1 if fails else 0)
