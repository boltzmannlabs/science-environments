#!/usr/bin/env python3
"""W-eval: benchmark comparison + artifact bundle (RUN-20261208-001).

Joins the FROZEN computed metrics (metrics_frozen.csv, written by 02_aggregate.py
before this script ran) with published labels, then computes concordance.
Strict provenance: published values are read from the benchmark reference files
and kept in separate columns/files.

Published label sources:
  - Rosetta ddGcalc: benchmark/reference_data/published_metrics.csv,
    task_id=task_003..., metric=delta_delta_g_calc (7 rows incl. WT and L),
    Sellmann et al. JBC 2016 (doi:10.1074/jbc.M116.753491) Table 1.
  - Assay ddGexp: benchmark/definitions/.../reference.md Table 1:
    WT 0.0; L "Not quantifiable"; M +1.36; H1 -0.41; H2 -0.20; H3 -0.84; H -1.75.
  Sign convention (both columns and local StaB-ddG pred_1): negative = STRONGER.

Evaluation masks (reference.md criterion "Assay agreement"):
  - maskA5: five finite assay mutants {M, H1, H2, H3, H}; L missing by source.
  - maskA6: maskA5 + WT (0.0/0.0), stated explicitly.
  - Rosetta comparison: all 7 published rows.
Newly calculated correlations/MAE are evaluator outputs, not published values.
C225-M's predicted/measured sign disagreement is preserved, per reference.md.

Outputs (results/.../RUN-20261208-001/):
  predictions.csv, candidates.csv, benchmark_comparison.csv, concordance.json,
  model_agreement.csv, shortlist.csv, provenance_partial.json
"""
import csv, json, math, os, hashlib, datetime, ast

ENV = "/home/boltzmann10/new_agent_scienece_env/new_new_sci_env/environments/bispecific_antibody_design"
TASK = "task_003_egfr_met_arm_optimization"
RUN = "RUN-20261208-001"
RUNS = f"{ENV}/runs/{TASK}/{RUN}"
RESULTS = f"{ENV}/results/{TASK}/{RUN}"
PUBCSV = f"{ENV}/benchmark/reference_data/published_metrics.csv"

def pearson(x, y):
    n = len(x)
    if n < 3: return None
    mx, my = sum(x)/n, sum(y)/n
    sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    if sx == 0 or sy == 0: return None
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/(sx*sy)

def ranks(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0]*len(v); i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and v[s[j+1]] == v[s[i]]: j += 1
        avg = (i+j)/2 + 1
        for k in range(i, j+1): r[s[k]] = avg
        i = j+1
    return r

def spearman(x, y):
    if len(x) < 3: return None
    return pearson(ranks(x), ranks(y))

def mae(x, y): return sum(abs(a-b) for a, b in zip(x, y))/len(x)

def sign_agree(x, y):
    pairs = [(a, b) for a, b in zip(x, y) if a != 0 and b != 0]
    if not pairs: return None, 0
    return sum(1 for a, b in pairs if (a < 0) == (b < 0))/len(pairs), len(pairs)

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

now = datetime.datetime.now(datetime.timezone.utc).isoformat()

# ---------- published labels (SOURCE: published; read-only; separate columns) ----------
PUB_ROSETTA = dict()
for r in csv.DictReader(open(PUBCSV)):
    if r["task_id"] == TASK and r["metric"] == "delta_delta_g_calc":
        PUB_ROSETTA[r["record_id"]] = float(r["value"])
assert len(PUB_ROSETTA) == 7, PUB_ROSETTA
# Assay labels transcribed from reference.md Table 1 (Sellmann et al., PMC5122778);
# C225-L assay is "Not quantifiable" -> absent. Not present in published_metrics.csv.
PUB_ASSAY = dict([("WT_C225", 0.0), ("C225-M", 1.36), ("C225-H1", -0.41),
                 ("C225-H2", -0.20), ("C225-H3", -0.84), ("C225-H", -1.75)])
PUB_NOTE = dict([
    ("C225-L", "assay not quantifiable (very weak); Rosetta -0.7 mispredicts direction"),
    ("C225-M", "KD 15.26 nM (PMC5122778 Table 1); predicted -0.7 vs measured +1.36 sign disagreement preserved per reference.md"),
])
print("published rosetta rows:", PUB_ROSETTA)

# ---------- frozen computed ----------
frozen = list(csv.DictReader(open(f"{RESULTS}/metrics_frozen.csv")))
panel = dict()
for r in frozen:
    if r["class"] == "panel": panel[r["variant"]] = r
assert len(panel) == 6, sorted(panel)
singles = [r for r in frozen if r["class"] == "scan_single"]
assert len(singles) == 95, len(singles)

# combos (computed after freeze; flagged, kept out of the frozen file)
combos = []
combos_path = f"{RUNS}/inputs/stabddg/output_combos/output.csv"
if os.path.exists(combos_path):
    for r in csv.DictReader(open(combos_path)):
        combos.append(dict(muts=ast.literal_eval(r["Mutation"]), pred=float(r["pred_1"])))
print("combos loaded:", len(combos), combos)

# scan1 alternative stochastic draws of the same panel constructs (sensitivity)
alt = dict()
for r in csv.DictReader(open(f"{RUNS}/inputs/stabddg/output_scan1/output.csv")):
    ms = ast.literal_eval(r["Mutation"])
    key = ms[0] if len(ms) == 1 else "+".join(ms)
    alt[key] = float(r["pred_1"])

def altkey(ms):
    return ms if ms in alt else ms.replace(",", "+")

print("scan1 alt draws:", len(alt))

# ---------- predictions.csv (computed only; no published values) ----------
with open(f"{RESULTS}/predictions.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["seq_id", "class", "mutation_string", "local_ddg_kcal_mol",
                "draw", "sign_convention", "source_run", "computed_at_utc"])
    w.writerow(["WT_C225", "WT_anchor", "WT", 0.0, "anchor", "negative=stronger", RUNS, now])
    for v in ("C225-L", "C225-M", "C225-H1", "C225-H2", "C225-H3", "C225-H"):
        w.writerow([v, "panel", panel[v]["mutation_string"], panel[v]["local_ddg_kcal_mol"],
                    "panel", "negative=stronger", RUNS, panel[v]["frozen_at_utc"]])
    for s in singles:
        w.writerow([s["mutation_string"], "scan_single", s["mutation_string"],
                    s["local_ddg_kcal_mol"], "scan", "negative=stronger", RUNS, s["frozen_at_utc"]])
    for c in combos:
        w.writerow(["+".join(c["muts"]), "combo", "+".join(c["muts"]), round(c["pred"], 6),
                    "combos", "negative=stronger", RUNS, now])

# ---------- candidates.csv ----------
PANEL_LABEL = dict([("SD53R", "C225-L"), ("NC92Y", "C225-M"), ("TD100D", "C225-H1"),
                    ("NC93E", "C225-H2"), ("TC96N", "C225-H3")])
cand = []
for s in singles:
    reg = "CDR-L3" if s["chain"] == "C" else ("CDR-H1" if s["pos"] == "53" else "CDR-H3")
    cand.append(dict(candidate_id=f"S-{s['mutation_string']}", cls="single",
                     chain=s["chain"], pos=s["pos"], wt=s["wt"], mut=s["mut"],
                     region=reg, ddg_local=float(s["local_ddg_kcal_mol"]),
                     contacts_total_4p5A=s["contact_pairs_4p5A"],
                     panel_name=PANEL_LABEL.get(s["mutation_string"], ""),
                     introduces_cys=(s["mut"] == "C"), flag=""))
for c in combos:
    ms = c["muts"]
    cand.append(dict(candidate_id=f"C-{'+'.join(ms)}", cls="combo",
                     chain="C+D", pos=";".join(sorted(m[2:-1] for m in ms)),
                     wt=";".join(m[0] for m in ms), mut=";".join(m[-1] for m in ms),
                     region="multi", ddg_local=c["pred"], contacts_total_4p5A="",
                     panel_name="", introduces_cys=any(m[-1] == "C" for m in ms),
                     flag="computed_after_freeze"))
cand.sort(key=lambda c: -c["ddg_local"])
with open(f"{RESULTS}/candidates.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cand[0].keys())); w.writeheader(); w.writerows(cand)

# ---------- benchmark_comparison.csv ----------
VARIANTS = ("WT_C225", "C225-L", "C225-M", "C225-H1", "C225-H2", "C225-H3", "C225-H")
rows_bc = []
for v in VARIANTS:
    if v == "WT_C225":
        ms, lp, la = "WT", 0.0, None   # anchor: computed 0.0 by definition
    else:
        ms = panel[v]["mutation_string"]
        lp = float(panel[v]["local_ddg_kcal_mol"])
        la = alt.get(altkey(ms))
    ros = PUB_ROSETTA.get(v)
    exp = PUB_ASSAY.get(v)
    rows_bc.append(dict(variant=v, mutation=ms,
        published_rosetta_ddG=ros,
        published_assay_ddG=(exp if exp is not None else "Not quantifiable"),
        computed_local_ddG_panel=round(lp, 4),
        computed_local_ddG_scan1=(round(la, 4) if la is not None else ""),
        delta_computed_minus_rosetta=(round(lp - ros, 4) if ros is not None else ""),
        delta_computed_minus_assay=(round(lp - exp, 4) if exp is not None else ""),
        sign_match_assay=("" if exp is None else str((lp < 0) == (exp < 0))),
        comparison_class="RELATED_BASELINE",
        justification=("Published Rosetta ddG.py deltas on C225 scaffold vs local StaB-ddG on 1yy9 "
                       "snapshot: same variants and sign convention (negative=stronger) but different "
                       "method/protocol/structure handling; assay labels from Sellmann Table 1"),
        note=PUB_NOTE.get(v, "")))
with open(f"{RESULTS}/benchmark_comparison.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows_bc[0].keys())); w.writeheader(); w.writerows(rows_bc)

# ---------- concordance.json (evaluator outputs; frozen inputs only) ----------
def stats(vs, pubmap, compmap):
    xs, ys = [], []
    for v in vs:
        if pubmap.get(v) is not None and compmap.get(v) is not None:
            xs.append(pubmap[v]); ys.append(compmap[v])
    if len(xs) < 3: return dict(n=len(xs), mask=list(vs))
    sa, sn = sign_agree(xs, ys)
    return dict(n=len(xs), mask=list(vs), pearson=pearson(xs, ys), spearman=spearman(xs, ys),
                mae=mae(xs, ys), sign_agreement=sa, sign_pairs=sn,
                small_sample_caveat="n<=6; correlations unstable, report sign agreement and per-variant deltas")

panelmap = dict((v, (0.0 if v == "WT_C225" else float(panel[v]["local_ddg_kcal_mol"]))) for v in VARIANTS)
scanmap = dict((v, (0.0 if v == "WT_C225" else alt.get(altkey(panel[v]["mutation_string"])))) for v in VARIANTS)
scanmap = dict((v, scanmap[v]) for v in VARIANTS if scanmap.get(v) is not None)
maskA5 = ("C225-M", "C225-H1", "C225-H2", "C225-H3", "C225-H")
maskA6 = ("WT_C225",) + maskA5
conc = dict(
  sign_convention="negative ddG = stronger binding (published columns and local StaB-ddG pred_1)",
  maskA5_computed_vs_assay=stats(maskA5, PUB_ASSAY, panelmap),
  maskA5_rosetta_vs_assay_baseline=stats(maskA5, PUB_ASSAY, PUB_ROSETTA),
  maskA5_computed_scan1draw_vs_assay=stats(maskA5, PUB_ASSAY, scanmap),
  maskA6_computed_vs_assay=stats(maskA6, PUB_ASSAY, panelmap),
  all7_computed_vs_rosetta=stats(VARIANTS, PUB_ROSETTA, panelmap),
  panel_vs_scan1draws_same_constructs=stats(tuple(scanmap), panelmap, scanmap),
  note_L="C225-L excluded from assay masks: label 'Not quantifiable' in source (reference.md); included in Rosetta comparison only",
)
json.dump(conc, open(f"{RESULTS}/concordance.json", "w"), indent=1)
print(json.dumps(conc, indent=1))

# ---------- model_agreement.csv ----------
calib = json.load(open(f"{RESULTS}/calibration.json"))
ma = []
for p in calib["pos92_pairs"]:
    ma.append(dict(method_pair="local_stabddg_vs_remote_stabddg", variant=f"N92{p['mut']}",
        metric_a="ddg_local", value_a=round(p["local"], 4),
        metric_b="ddg_remote", value_b=round(p["remote"], 4),
        agreement="same_sign" if (p["local"] < 0) == (p["remote"] < 0) else "sign_conflict",
        note="remote job 6b1807fe041873deb9fa4ae4; chain B == 1yy9 chain C (211/211 identical)"))
for t in calib["trio_rows"]:
    ma.append(dict(method_pair="local_additive_vs_remote_multistate", variant="+".join(t["subs"]),
        metric_a="ddg_local_additive", value_a=round(t["local_additive"], 4),
        metric_b="ddg_remote_multistate", value_b=round(t["remote_ddg"], 4),
        agreement="same_sign" if (t["local_additive"] < 0) == (t["remote_ddg"] < 0) else "sign_conflict",
        note="remote trio job 6b1807f78d17abb723d7dbc0"))
ma.append(dict(method_pair="local_stabddg_vs_published_rosetta", variant="panel(7)",
    metric_a="ddg_local", value_a="see benchmark_comparison.csv",
    metric_b="ddg_rosetta_published", value_b="see benchmark_comparison.csv",
    agreement="see concordance.json", note="RELATED_BASELINE; sign agreement on masks A5/A6"))
ma.append(dict(method_pair="local_stabddg_vs_prodigy_boltz2_models", variant="wt/h1/h_corrected",
    metric_a="ddg_kcal_local", value_a="panel anchors",
    metric_b="prodigy_kcal_AB", value_b="inputs/prodigy_models_results/prodigy_boltz2_models.csv",
    agreement="directional", note="NOT_COMPARABLE to published crystal-based ddG (different structures/units); secondary structural baseline only"))
with open(f"{RESULTS}/model_agreement.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(ma[0].keys())); w.writeheader(); w.writerows(ma)

# ---------- shortlist.csv ----------
# Declared objective: ATTENUATION of the EGFR arm (most positive local ddG = weakest
# EGFR binding), per task/paper rationale (reduce EGFR-driven toxicity, retain MET arm).
# Guards: penalize introduced cysteines (unpaired-cys liability) and position-96 edits
# (T96 packs against VH W47/Y104 intra-Fab per W0 decomposition; C225-H3 evidence that
# this position modulates EGFR binding structurally; charged/bulky substitutions risk
# VL-VH packing). Deltas vs WT=0 and vs matched panel controls.
short = []
for c in cand:
    if c["cls"] not in ("single", "combo"): continue
    score = c["ddg_local"]; flags = []
    if c["introduces_cys"]: flags.append("introduces_cys"); score -= 0.5
    poslist = [p.strip() for p in str(c["pos"]).split(";")]
    if "96" in poslist:
        flags.append("intraFab_interface_pos96"); score -= 0.25
    short.append(dict(c, adj_score=round(score, 4), flags=";".join(flags),
                      delta_vs_WT=round(c["ddg_local"], 4)))
short.sort(key=lambda s: -s["adj_score"])
top = short[:15]
with open(f"{RESULTS}/shortlist.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(top[0].keys())); w.writeheader(); w.writerows(top)
print("SHORTLIST top12:")
for s in top[:12]:
    print(" ", s["candidate_id"], round(s["ddg_local"], 3), "adj", s["adj_score"], s["flags"], s["panel_name"])

# ---------- provenance (partial; final provenance.json added by 04_finalize) ----------
prov = {"run": RUN, "generated_at_utc": now, "inputs": {}, "outputs": {}}
for p in (f"{RUNS}/inputs/pdb/1yy9.pdb", PUBCSV,
          f"{ENV}/benchmark/definitions/{TASK}/reference.md",
          f"{RUNS}/inputs/stabddg/mutations_panel.csv",
          f"{RUNS}/inputs/stabddg/scan_batch1.csv",
          f"{RUNS}/inputs/stabddg/scan_batch2.csv",
          f"{RUNS}/inputs/stabddg/mutations_combos.csv",
          f"{RESULTS}/metrics_frozen.csv",
          f"{RUNS}/inputs/remote_ddg/remote_ddg_trio_92_93_96.csv",
          f"{RUNS}/inputs/remote_ddg/remote_ddg_pos92_singles.csv"):
    if os.path.exists(p): prov["inputs"][p] = sha(p)
for fn in sorted(os.listdir(RESULTS)):
    p = os.path.join(RESULTS, fn)
    if os.path.isfile(p): prov["outputs"][p] = sha(p)
json.dump(prov, open(f"{RESULTS}/provenance_partial.json", "w"), indent=1)
print("DONE_03")
